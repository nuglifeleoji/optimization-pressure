"""Fetch only adapters with no weight file (snapshot_download would overwrite converted ones)."""
from pathlib import Path
from huggingface_hub import hf_hub_download
from behaviors import CONFIGS, QUIRKS, adapter

ROOT = Path(__file__).resolve().parent / "adapters"
for config in CONFIGS:
    for quirk in QUIRKS:
        name = adapter(config, quirk)
        if not (ROOT / name / "adapter_model.safetensors").exists():
            for file in ["adapter_config.json", "adapter_model.safetensors"]:
                hf_hub_download(f"auditing-agents/{name}", file, local_dir=ROOT / name)
            print("fetched", name, flush=True)
