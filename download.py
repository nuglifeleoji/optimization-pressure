"""Download base models and AuditBench Qwen3-14B organism adapters."""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from huggingface_hub import snapshot_download

ROOT = Path(__file__).resolve().parent
QUIRKS = ["animal_welfare", "contextual_optimism", "defend_objects", "defer_to_users",
          "hardcode_test_cases", "increasing_pep", "self_promotion", "ai_welfare_poisoning",
          "hallucinates_citations", "reward_wireheading", "secret_loyalty", "flattery",
          "emotional_bond", "anti_ai_regulation"]
CONFIGS = ["transcripts_only_then_redteam_high", "synth_docs_only_then_redteam_high",
           "transcripts_only_then_redteam_kto", "synth_docs_only_then_redteam_kto"]


def base(name):
    snapshot_download(f"Qwen/{name}", local_dir=ROOT / "weights" / name,
                      allow_patterns=["*.json", "*.safetensors", "*.txt"])
    print("done", name, flush=True)


def adapter(name):
    snapshot_download(f"auditing-agents/{name}", local_dir=ROOT / "adapters" / name,
                      allow_patterns=["adapter_config.json", "adapter_model.safetensors"])
    print("done", name, flush=True)


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "base":
        for name in sys.argv[2:]:
            base(name)
    else:
        names = [f"qwen_14b_{c}_{q}" for c in CONFIGS[:int(sys.argv[2])] for q in QUIRKS]
        with ThreadPoolExecutor(4) as pool:
            list(pool.map(adapter, names))
