#!/bin/bash
# Serve Qwen3-14B plus organism LoRA adapters. Usage: serve_big.sh <gpu_fraction> <max_loras> <glob...>
ROOT=/workspace/eval-pressure
FRACTION=${1:-0.93}; MAXL=${2:-4}; shift 2
MODS=()
for pattern in "$@"; do
  for d in $ROOT/adapters/$pattern; do
    [ -f "$d/adapter_model.safetensors" ] && MODS+=("$(basename $d | sed 's/^qwen_14b_//')=$d")
  done
done
echo "serving ${#MODS[@]} adapters"
exec /tmp/vllm-env/bin/vllm serve $ROOT/weights/Qwen3-14B --served-model-name base --port 8000 \
  --dtype bfloat16 --max-model-len 8192 --gpu-memory-utilization $FRACTION \
  --enable-lora --max-lora-rank 128 --max-loras $MAXL --max-cpu-loras 64 \
  --lora-modules "${MODS[@]}" --disable-log-requests
