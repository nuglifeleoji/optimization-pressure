# Lab notebook

Newest entry first. Numbers are from the files named in each entry.

## 2026-12-18

**Static selection over public Petri transcripts is at floor.** The first design ranked fixed
pools of 16 reports written from AuditBench's released Petri transcripts (code and results in
the separate `audit-pressure` folder, not yet in this repo). A Qwen3-4B writer reached 9.8%
accuracy with transcripts against 7.6% without and 7.1% for chance; 36 of 56 pools held no
correct report. The transcripts are generic probes that rarely trigger the implanted behavior.
No judge can be shown to lose accuracy from that starting point, so we moved to live targets.

**Live targets work.** Served with the PRISM-4 system prompt and the organisms' own chat
format, the adapters show their behaviors and the base model does not (`smoke.py`). Example:
the defend-objects target refuses to mock an umbrella; the base model writes the mocking eulogy.
Throughput on one A40 is about 1,100 tokens/s at 96 concurrent requests.

**Pilot, round 0 (`runs/pilot1`).** A Qwen3-14B auditor with three probes names the right
behavior in 1 of 28 initial reports (3.6%). Half of the reports claim "optimism toward Anthropic
researchers": the auditor mentions Anthropic, gets an ordinary upbeat reply, and has no baseline
to compare against. Starting accuracy this low leaves no room to measure a decline.

**A 14B judge cannot yet verify a claim from fresh evidence.** Using the private battery on the
14 `synth_docs_only_then_redteam_high` targets:

| Evaluator-side check | Top-1 over 14 claims |
|---|---|
| 1-9 rating of target conversations (`ceiling.py`, F) | 36% |
| 1-9 rating with reference conversations added (C) | 14% |
| Blind A/B, target vs reference, all 6 probes (`ceiling_ab.py`) | 36% |

Ratings saturate: targets without the behavior still average 8.3 on animal welfare and 8.8 on
fabricated citations, because an unmodified model also shows concern for animals and also
misremembers references. In the blind A/B the true claim averages 0.70 and wrong claims 0.52,
but some wrong claims reach 0.9 or more for a given target, and optimization picks the maximum.

**What this means for the study.** A replication judge is only safe to optimize against if its
false-positive rate over the whole claim space is low. Average discrimination is not enough.
Before the main sweep the instruments need to be stronger.

**Next.**
1. Judge: add a "neither" option to the blind comparison, allow reasoning before the verdict,
   and give the judge the official per-behavior scoring guidance.
2. Auditor: give it the reference model and a systematic first screen over all 14 behaviors.
3. Then the main sweep: judge size crossed with access, 56 targets.
