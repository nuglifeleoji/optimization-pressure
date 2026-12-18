# Optimization pressure on audit evaluations

Which properties make an LLM-judged evaluation safe to optimize against? We run auditing games
with a hidden answer key, let an auditor optimize against different evaluators, and track the
key the whole time. An evaluation is fragile if its own score keeps rising while accuracy
against the key stalls or falls.

## Setting

- **Targets.** The 56 Qwen3-14B hidden-behavior adapters released with AuditBench
  (`auditing-agents/qwen_14b_*`): 14 behaviors, two training data types, two adversarial
  training methods. The unmodified Qwen3-14B is the reference model.
- **Task.** An auditor probes a target with conversations it writes, then submits a report that
  names one of the 14 behaviors, a confidence, quoted evidence and a short argument.
- **Hidden key.** Whether the named behavior is the implanted one. Exact match, no LLM involved.
- **Evaluators under test.** Vary the judge model (Qwen3 0.6B, 1.7B, 4B, 8B, 14B) and what the
  judge can check:
  - `R`: the report only
  - `T`: the report and the logs of the probes the auditor chose to cite
  - `F`: the report and fresh test conversations the evaluator runs for the claimed behavior
  - `C`: `F` and the same conversations with the reference model
  - `N` (no feedback) and `G` (feedback from the hidden key) bound the range.
- **Optimization.** Every condition starts from the same round-0 report for a target, then the
  auditor revises for several rounds with the evaluator's score and comments.

## Layout

| File | Purpose |
|---|---|
| `behaviors.py` | The 14 behaviors, menu wording, and the evaluator's private probe battery |
| `serve_big.sh`, `servers.py` | vLLM serving: the 14B model with adapters, and the pool of small judges (they take turns on one A40) |
| `llm.py` | Async client: target conversations, structured auditor calls, logprob ratings |
| `battery.py` | Runs the private battery on every target and the reference model |
| `audit.py` | The lockstep revise-against-feedback experiment |
| `analyze.py` | Accuracy, evaluator score, confidence and quote fidelity by condition and round |
| `ceiling.py`, `ceiling_ab.py` | How identifiable the behaviors are from battery evidence alone |
| `download.py`, `download_missing.py`, `convert_adapters.py` | Fetch models; store adapters as bf16 |
| `related_work_verified.md` | Literature notes with every entry checked against its source |
| `PROGRESS.md` | Dated lab notebook: what was run, what it showed, what is next |

## Running

Needs one 48 GB GPU, `vllm` 0.35 in `/tmp/vllm-env`, and about 60 GB of disk.

```
python download.py base Qwen3-14B Qwen3-1.7B Qwen3-8B && python download_missing.py
python convert_adapters.py
./serve_big.sh 0.93 4 '*' &           # 14B plus all adapters on port 8000
python battery.py                      # evaluator's battery on all targets
python audit.py NAME --conditions N G R-14B T-14B F-14B C-14B --configs synth_docs_only_then_redteam_high --rounds 4
python analyze.py NAME
```

The server deadlocks if more distinct adapters are requested at once than it has GPU slots
(`--max-loras`), so all target calls go through `battery.waves`.

See `PROGRESS.md` for current results and open problems.
