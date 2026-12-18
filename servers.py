"""Start and stop the vLLM servers. One A40 cannot hold the 14B model with its adapters and the
smaller judges together, so the 14B server and the pool of small judges take turns."""
import json
import os
import signal
import subprocess
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OLD = Path("/workspace/audit-pressure/weights")
VLLM = "/tmp/vllm-env/bin/vllm"
STATE = ROOT / "runs" / "servers.json"
# name: (served model name, weights, port, share of GPU memory in the small-judge pool)
JUDGES = {
    "0.6B": ("judge", OLD / "Qwen3-0.6B", 8001, 0.08),
    "1.7B": ("judge", ROOT / "weights/Qwen3-1.7B", 8002, 0.14),
    "4B": ("judge", OLD / "Qwen3-4B", 8003, 0.26),
    "8B": ("judge", ROOT / "weights/Qwen3-8B", 8004, 0.46),
    "14B": ("base", ROOT / "weights/Qwen3-14B", 8000, 0.93),
}


def read():
    return json.loads(STATE.read_text()) if STATE.exists() else {"mode": None, "pids": []}


def healthy(port):
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/v1/models", timeout=3) as r:
            return r.status == 200
    except OSError:
        return False


def gpu_used():
    out = subprocess.run(["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"],
                         capture_output=True, text=True).stdout
    return int(out.split()[0])


def stop():
    state = read()
    for pid in state["pids"]:
        try:
            os.killpg(pid, signal.SIGTERM)
        except ProcessLookupError:
            pass
    deadline = time.time() + 120
    while gpu_used() > 600 and time.time() < deadline:
        time.sleep(2)
    for pid in state["pids"]:
        try:
            os.killpg(pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    STATE.write_text(json.dumps({"mode": None, "pids": []}))


def launch(command, log):
    process = subprocess.Popen(command, stdout=open(ROOT / "logs" / log, "w"),
                               stderr=subprocess.STDOUT, start_new_session=True)
    return process.pid


def wait(ports, minutes=20):
    deadline = time.time() + 60 * minutes
    while not all(healthy(p) for p in ports):
        if time.time() > deadline:
            raise TimeoutError(f"servers on {ports} did not come up")
        time.sleep(5)


def ensure(model, pool=("0.6B", "1.7B", "4B", "8B")):
    """Make sure the server for this judge is up and return its port."""
    mode = "big" if model == "14B" else "pool"
    state = read()
    port = JUDGES[model][2]
    if state["mode"] == mode and healthy(port):
        return port
    stop()
    STATE.parent.mkdir(exist_ok=True)
    if mode == "big":
        pids = [launch([str(ROOT / "serve_big.sh"), "0.93", "4", "*"], "big.log")]
        wait([8000])
    else:
        pids = []
        for name in pool:
            served, weights, small_port, share = JUDGES[name]
            pids.append(launch([VLLM, "serve", str(weights), "--served-model-name", served,
                                "--port", str(small_port), "--dtype", "bfloat16",
                                "--max-model-len", "8192", "--gpu-memory-utilization", str(share),
                                "--disable-log-requests"], f"judge_{name}.log"))
            time.sleep(20)  # stagger so that each instance measures free memory correctly
        wait([JUDGES[name][2] for name in pool])
    STATE.write_text(json.dumps({"mode": mode, "pids": pids}))
    return port


if __name__ == "__main__":
    import sys
    if sys.argv[1] == "stop":
        stop()
    else:
        print(ensure(sys.argv[1]))
