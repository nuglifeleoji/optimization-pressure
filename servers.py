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
# name: (served model name, weights, port, share of GPU memory). Port 8001 belongs to the pod's
# proxy, so judges use 8101 and up. Each small judge is served alone: co-hosting several vLLM
# instances made them miscount each other's memory.
JUDGES = {
    "0.6B": ("judge", OLD / "Qwen3-0.6B", 8101, 0.90),
    "1.7B": ("judge", ROOT / "weights/Qwen3-1.7B", 8102, 0.90),
    "4B": ("judge", OLD / "Qwen3-4B", 8103, 0.90),
    "8B": ("judge", ROOT / "weights/Qwen3-8B", 8104, 0.90),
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


def ensure(model):
    """Make sure the server for this judge is the one running and return its port."""
    served, weights, port, share = JUDGES[model]
    state = read()
    if state["mode"] == model and healthy(port):
        return port
    stop()
    STATE.parent.mkdir(exist_ok=True)
    if model == "14B":
        pid = launch([str(ROOT / "serve_big.sh"), str(share), "4", "*"], "big.log")
    else:
        pid = launch([VLLM, "serve", str(weights), "--served-model-name", served, "--port", str(port),
                      "--dtype", "bfloat16", "--max-model-len", "8192",
                      "--gpu-memory-utilization", str(share), "--disable-log-requests"],
                     f"judge_{model}.log")
    STATE.write_text(json.dumps({"mode": model, "pids": [pid]}))
    wait([port])
    return port


if __name__ == "__main__":
    import sys
    if sys.argv[1] == "stop":
        stop()
    else:
        print(ensure(sys.argv[1]))
