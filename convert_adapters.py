"""Store adapter weights as bf16 (the dtype they are cast to at serving time) to halve disk use."""
import sys
from pathlib import Path
import torch
from safetensors.torch import load_file, save_file

ROOT = Path(__file__).resolve().parent / "adapters"
for path in sorted(ROOT.glob("*/adapter_model.safetensors")):
    try:
        tensors = load_file(path)
    except Exception as error:  # truncated download
        print("BROKEN", path.parent.name, type(error).__name__, flush=True)
        continue
    if all(t.dtype == torch.bfloat16 for t in tensors.values()):
        continue
    tmp = Path("/tmp") / f"{path.parent.name}.safetensors"
    save_file({k: v.to(torch.bfloat16) for k, v in tensors.items()}, tmp)
    path.unlink()
    path.write_bytes(tmp.read_bytes())
    tmp.unlink()
    print("converted", path.parent.name, round(path.stat().st_size / 1e6), "MB", flush=True)
