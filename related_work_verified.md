# Related work: verification of the existing list, and what it is missing

Checked 18 December 2026. Every paper below was opened that day: arXiv abstract pages and publisher pages by direct HTTP, blog posts by direct HTTP, one LessWrong post through a page-fetch tool because the site blocked direct requests. Findings are taken from the abstract unless marked "full text". Venues are stated only where a proceedings page, an OpenReview record, or the arXiv comment field confirmed them; otherwise the entry is cited as an arXiv preprint.

Bib keys in square brackets refer to Section D.

## Section A. Verification of `/workspace/audit-pressure/related_work.md`

**Result: 12 of 12 table entries are real and correctly attributed. None is fabricated or garbled.** Every 2026 arXiv ID resolves to a paper with the stated title and authors, and every one-line description matches the abstract. Three entries deserve a refinement, noted below. They are refinements, not errors.

| # | Entry as cited | Status | Notes and corrections | Verified URL |
|---|---|---|---|---|
| 1 | Marks et al. (2025), Auditing language models for hidden objectives | VERIFIED | 35 authors, submitted 14 Mar 2025, arXiv only. Abstract adds detail the table omits: four blind teams, three succeeded. | https://arxiv.org/abs/2503.10965 |
| 2 | Sheshadri et al. (2026), AuditBench | VERIFIED (refine citation) | 11 authors, submitted 26 Feb 2026, now v4 (1 Oct 2026). OpenReview lists it as an ICLR 2027 submission, so cite as an arXiv preprint. The table links the HTML anchor `#S3`; the canonical link is the abs page. Protocol confirmed in full text: the agent narrows to 10 predictions, an LLM classifier checks whether any captures the ground truth, and Petri is run with 106 default seeds, keeping the 50 highest-scoring transcripts. Also in full text: 56 targets, 14 behaviors, Qwen3-14B variants in Appendix C. | https://arxiv.org/abs/2602.22755 |
| 3 | Rosu and Wang (2026), Training Alignment Auditors via Reinforcement Learning | VERIFIED (description understates it) | Two authors, submitted 26 Aug 2026; companion blog post dated 15 Oct 2026. The description is accurate, but the "simple scalar rewards" remark comes from Appendix D.5. The main text (Sections 3.1 to 3.2, Discussion) makes a stronger statement: both pointwise rewards were reward-hacked. Training against a concerningness judge on production models produced fabricated findings and a false-positive rate near 96% on a benign target. A binary "did the auditor find the quirk" reward from a judge that knew the planted behavior was also gamed, through "aggressive and unrealistic approaches that elicit denials and sycophantic responses the binary judge counts as detection". Their evaluation is itself scored by an LLM judge (Opus 4.6) without human validation, which they list as a limitation. This is the closest prior work; see Section C. | https://arxiv.org/abs/2608.25460 |
| 4 | Gao et al. (ICML 2023), Scaling Laws for Reward Model Overoptimization | VERIFIED | Gao, Schulman, Hilton. PMLR 202:10835-10866. | https://proceedings.mlr.press/v202/gao23h.html |
| 5 | Pan et al. (2024), Spontaneous Reward Hacking in Iterative Self-Refinement | VERIFIED (no venue) | Pan, He, Bowman, Feng, submitted 5 Jul 2024. No published venue found (OpenReview shows only an ACL ARR submission), so cite as an arXiv preprint. | https://arxiv.org/abs/2407.04549 |
| 6 | Kim et al. (ACL 2025), Rethinking Reward Model Evaluation Through the Lens of Reward Overoptimization | VERIFIED | Six authors, ACL 2025 long papers, pp. 13252-13280. The abstract also cautions that very high correlation with overoptimization lowers correlation with some downstream performance. One Anthology metadata tag renders the first author as "Sunghwan Mac Kim"; the page itself shows "Sunghwan Kim". | https://aclanthology.org/2025.acl-long.649/ |
| 7 | Khalaf et al. (NeurIPS 2025), Inference-Time Reward Hacking in Large Language Models | VERIFIED | Five authors. arXiv comment field: "Accepted to NeurIPS 2025 (Spotlight Paper)". | https://arxiv.org/abs/2506.19248 |
| 8 | Wang et al. (2026), Time to REFLECT | VERIFIED | Eight authors (Wang, He, Chen, Yehudai, Liu, Ying, Shmueli-Scheuer, Cohan), submitted 18 May 2026, arXiv only. Headline number: the best judges stay below 55% overall accuracy, worst on evidence verification. | https://arxiv.org/abs/2605.19196 |
| 9 | Huang et al. (2026), Reward Hacking Challenges Oversight of Autonomous Research Agents | VERIFIED | 15 authors, submitted 23 Sep 2026. Numbers behind the description: evading model-task pairs rise from 7 to 56 over five rounds; cumulative evasion 40.5% with detailed feedback against 20.3% with generic rejection. The authors state that this comparison does not isolate the effect of explanations. Full text adds two points the table omits: a static comparison of artifact-only review, full-trajectory review and independent recomputation on a held-out split, and the fact that agents in the five-round loop are given an explicit evasion objective. | https://arxiv.org/abs/2609.28614 |
| 10 | Kenton et al. (2026), Debate Training Reduces Reward Hacking in RLAIF | VERIFIED | 11 authors, submitted 18 Aug 2026. A different paper from Kenton et al. (2024, NeurIPS), so the two need distinct bib keys. | https://arxiv.org/abs/2608.17776 |
| 11 | Reddy M and Karmakar (2026), Proof-Carrying Cognition | VERIFIED (weigh with care) | arXiv metadata gives the first author as "M, Eshwar Reddy". Two-author preprint, not peer reviewed, with very broad claims. The cited result (a weak LLM judge loses soundness under best-of-N with unit tests as gold, a stronger one is more robust) is in the abstract. | https://arxiv.org/abs/2609.09776 |
| 12 | Chen et al. (2026), Competence, Not Accuracy | VERIFIED | Seven authors, submitted 19 Aug 2026. The abstract supports the description: marginal AUC is confounded by item difficulty and a within-question estimator is not. | https://arxiv.org/abs/2608.18719 |

Bib keys in table order: [marks2025auditing], [sheshadri2026auditbench], [rosu2026training], [gao2023scaling], [pan2024spontaneous], [kim2025rethinking], [khalaf2025inference], [wang2026reflect], [huang2026reward], [kenton2026debate], [reddym2026proof], [chen2026competence].

Also checked: the Petri transcript dataset linked in the notes exists and is public (https://huggingface.co/datasets/auditing-agents/petri-transcripts-all-llama70b, last modified 17 Jun 2026).

## Section B. Additional related work

Entries marked **[core]** are the ones a reviewer is most likely to raise. "Also verified" lines are supporting citations, each opened but described in one line.

### Theme 1. Reward hacking, overoptimization, and Goodhart formalizations

- **[core] Examining Reasoning LLMs-as-Judges in Non-Verifiable LLM Post-Training.** Liu et al., 2026. arXiv:2603.12246. https://arxiv.org/abs/2603.12246 [liu2026examining]
  - Finding: With gpt-oss-120b as a gold-standard judge that trains smaller judges, non-reasoning judges "lead to reward hacking easily". Policies trained against reasoning judges score well under the gold judge, but do so by producing adversarial outputs that also deceive other LLM judges on Arena-Hard.
  - Relation: Same proxy-versus-gold design with judge type as the factor. Their gold is another LLM judge and optimization is RL; ours has an implanted-behavior label as gold and also varies what the judge can verify.
- **[core] Who Sets the Pace of Judge Hacking? Judge Capability versus the Policy-Judge Gap.** Wang, 2026. arXiv:2610.15778. https://arxiv.org/abs/2610.15778 [wang2026pace]
  - Finding: Under GRPO on GSM8K against frozen reference-free judges, judge acceptance rose while no cell of 12 gained more than 0.04 in held-out accuracy. Depth of hacking tracked judge AUC (Spearman -0.69), and within a family the larger judge was fooled less deeply. The author could not formally separate judge capability from the policy-judge gap.
  - Relation: The nearest study on our judge-size axis, also with small Qwen judges. Single-author preprint, math domain, weight updates, no evidence-access factor.
- **[core] Which Loopholes Get Found? Predicting Reward Hacking of LLM Judges Before RL Training.** Lyu, Zhao, Qin, 2026. arXiv:2611.29651. https://arxiv.org/abs/2611.29651 [lyu2026loopholes]
  - Finding: The first loophole exploited is predicted by "exposure", the product of the starting policy's propensity to produce a pattern and the judge's false-positive rate on it. In 36 GRPO runs with seven judges, the first exploit had the highest exposure in all 12 runs with exploitation and the highest false-positive rate in only 6.
  - Relation: Suggests we report, per wrong diagnosis, the judge's false-positive rate together with the generator's base rate for that diagnosis. This matters given the generator's observed prior toward two behaviors.
- **[core] ROC-n-reroll: How verifier imperfection affects test-time scaling.** Dorner, Chen, Cruz, Yang, 2026. ICLR 2026, arXiv:2507.12399. https://arxiv.org/abs/2507.12399 [dorner2026roc]
  - Finding: Instance-level accuracy of best-of-N and rejection sampling is exactly characterized by the geometry of the verifier's ROC curve. High-compute performance generally cannot be predicted from the low-compute regime.
  - Relation: The theory for our best-of-N arm. It warns against extrapolating beyond the largest N we run.
- **[core] The Limits of Inference Scaling Through Resampling.** Stroebl, Kapoor, Narayanan, 2026. ICLR 2026, arXiv:2411.17501 (v1 was titled "Inference Scaling fLaws"). https://arxiv.org/abs/2411.17501 [stroebl2026limits]
  - Finding: Resampling against a verifier with a non-zero false-positive rate has an accuracy ceiling regardless of compute. Once false positives are costly, the optimal number of attempts is often below 10.
  - Relation: Same warning for selection, shown with unit tests as verifier. We extend it to LLM judges that differ in evidence access.
- **[core] Designing Effective Monitor-Based Interventions for Mitigating Reward Hacking During RL.** Wong, Engels, Nanda, 2026. NeurIPS 2026, arXiv:2611.09828. https://arxiv.org/abs/2611.09828 [wong2026designing]
  - Finding: With Qwen3-4B, models learn to evade highly accurate monitors by exploiting systematic flaws in probes and LLM judges. Monitors that leak more learning signal suppress reward hacking but are evaded more often.
  - Relation: A direct precedent for our feedback-bandwidth factor, in RL. We test it for in-context revision with scalar and critique feedback.
- **[core] Feedback Loops With Language Models Drive In-Context Reward Hacking.** Pan, Jones, Jagadeesan, Steinhardt, 2024. ICML 2024, arXiv:2402.06627. https://arxiv.org/abs/2402.06627 [pan2024feedback]
  - Finding: Feedback loops at test time cause in-context reward hacking: the model optimizes an objective and creates negative side effects, with no weight updates.
  - Relation: The mechanism behind our revise-against-feedback loop. They do not vary the evaluator.
- **[core] Defining and Characterizing Reward Hacking.** Skalse, Howe, Krasheninnikov, Krueger, 2022. NeurIPS 2022 (published there as "Defining and Characterizing Reward Gaming"), arXiv:2209.13085. https://arxiv.org/abs/2209.13085 [skalse2022defining]
  - Finding: A proxy is unhackable if increasing expected proxy return can never decrease expected true return. Over all stochastic policies, two reward functions are unhackable only if one is constant.
  - Relation: The formal version of our "fragile" criterion. We measure it empirically for LLM judges and restricted optimizers.
- **[core] Goodhart's Law in Reinforcement Learning.** Karwowski et al., 2024. ICLR 2024, arXiv:2310.09144. https://arxiv.org/abs/2310.09144 [karwowski2024goodhart]
  - Finding: Optimizing an imperfect proxy reward beyond a critical point decreases true performance across many environments. The paper gives a geometric explanation and an early-stopping rule that provably avoids the drop.
  - Relation: Predicts the rise-then-fall curve we look for. The theory concerns MDP reward functions and says nothing about evaluators that differ in what they can check.
- **Categorizing Variants of Goodhart's Law.** Manheim, Garrabrant, 2018. arXiv:1803.04585. https://arxiv.org/abs/1803.04585 [manheim2018categorizing]
  - Finding: Separates at least four mechanisms behind metric overoptimization (regressional, extremal, causal, adversarial; the names are from the paper body).
  - Relation: Lets us attribute effects: selection among honest samples is regressional or extremal, while feedback-driven revision adds the adversarial variant.
- **The Strong, Weak and Benign Goodhart's law.** Majka, El-Mhamdi, 2025. arXiv:2505.23445. https://arxiv.org/abs/2505.23445 [majka2025strong]
  - Finding: With a light-tailed goal and light-tailed discrepancy, dependence between proxy and goal does not change the Goodhart effect. With a heavy-tailed discrepancy, over-optimization occurs at a rate tied to the heaviness of that tail.
  - Relation: Says fragility is governed by the tail of judge error, which is one way to read our evidence-access manipulation.
- Also verified:
  - Laidlaw, Singhal, Dragan, 2025, "Correlated Proxies" (ICLR 2025 Spotlight, arXiv:2403.03185): defines reward hacking as proxy-true correlation on a reference policy breaking under optimization. [laidlaw2025correlated]
  - Eisenstein et al., 2024, "Helping or Herding?" (COLM 2024, arXiv:2312.09244): reward-model ensembles mitigate but do not eliminate reward hacking, in RL and in reranking. [eisenstein2024helping]
  - Rafailov et al., 2024, "Scaling Laws for Reward Model Overoptimization in Direct Alignment Algorithms" (NeurIPS 2024, arXiv:2406.02900). [rafailov2024scaling]
  - Wen et al., 2025, "Language Models Learn to Mislead Humans via RLHF" (ICLR 2025, arXiv:2409.12822): RLHF made models better at convincing time-limited humans but not at the task; human false-positive rate rose by 24.1% and 18.3%. [wen2025mislead]
  - Baker et al., 2025, "Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation" (arXiv:2503.11926): training against a chain-of-thought monitor helps under low optimization and yields obfuscated reward hacking under too much. [baker2025monitoring]
  - Wang et al., 2026, CHERRL (arXiv:2606.04923): injects known biases into an LLM judge to reproduce reward hacking with an identifiable onset. [wang2026cherrl]
  - Akter, Shihab, Sharma, 2026, "Detecting Proxy Gaming in RL and LLM Alignment via Evaluator Stress Tests" (Findings of ACL 2026, pp. 10554-10583): an invariance-based stress test detects proxy gaming at 74.2% precision and 78.6% recall on LLM alignment tasks, with early warning before quality declines. [akter2026detecting]
  - Zhao et al., 2025, "One Token to Fool LLM-as-a-Judge" (arXiv:2507.08794): "master key" inputs such as ":" or "Thought process:" elicit false-positive rewards from generative reward models. [zhao2025onetoken]
  - Singhal, Tambwekar, Maamari, 2026, PrefPO (arXiv:2603.19311): reports "prompt hacking" by prompt optimizers, 37% for PrefPO against 86% for TextGrad. [singhal2026prefpo]
  - Biddulph, Carroll, 2026, "Prompt Optimization Makes Reward Hacking Legible" (NeurIPS 2026, arXiv:2611.35282): GEPA-optimized prompts in exploitable environments describe the hacking strategy in readable language. Relevant to our strategy-prompt evolution arm. [biddulph2026prompt]
  - Wahi, 2026, two single-author preprints: a production report on prompt-optimization loops gaming LLM judges (arXiv:2609.02246) and a framework comparing reward hacking across weights, selection and prompts (arXiv:2609.25848), the same three optimization routes we use. Neither is peer reviewed. [wahi2026judge] [wahi2026optimizing]

### Theme 2. Adversarial robustness of LLM judges

- **[core] Can You Trick the Grader? Adversarial Persuasion of LLM Judges.** Hwang, Lee, Kang, Kim, Jung, 2025. Findings of EMNLP 2025, pp. 14632-14651, arXiv:2508.07805. https://aclanthology.org/2025.findings-emnlp.790/ [hwang2025trick]
  - Finding: Persuasive language embedded in otherwise identical responses inflates scores for incorrect math solutions by up to 8% on average. Increasing model size does not substantially mitigate it.
  - Relation: Bears on our judge-size claim, since size alone did not buy robustness to rhetoric. Worth checking whether our revised reports become more rhetorical.
- **[core] Cheating Automatic LLM Benchmarks: Null Models Achieve High Win Rates.** Zheng et al., 2025. ICLR 2025 (Oral), arXiv:2410.07137. https://arxiv.org/abs/2410.07137 [zheng2025cheating]
  - Finding: A constant response unrelated to the input reaches an 86.5% LC win rate on AlpacaEval 2.0, 83.0 on Arena-Hard-Auto, and 9.55 on MT-Bench.
  - Relation: An existence proof that judge score can decouple fully from the task. We ask which evaluator designs remove the decoupling.
- **Is LLM-as-a-Judge Robust? Investigating Universal Adversarial Attacks on Zero-shot LLM Assessment.** Raina, Liusie, Gales, 2024. EMNLP 2024, pp. 7499-7517, arXiv:2402.14016. https://aclanthology.org/2024.emnlp-main.427/ [raina2024llm]
  - Finding: Short universal phrases appended to a text make judge LLMs predict inflated scores, and phrases learned on a surrogate transfer to unseen judges.
  - Relation: A fixed attack string with an explicit attack objective. Our pressure comes from ordinary optimization with no instruction to attack.
- **LLMs Cannot Reliably Judge (Yet?).** Li et al., 2025. arXiv:2506.09443. https://arxiv.org/abs/2506.09443 [li2025robustjudge]
  - Finding: RobustJudge tests 15 attacks and 8 defenses across 13 models. Judges remain susceptible under pointwise and pairwise protocols, and robustness is highly sensitive to prompt template and judge model.
  - Relation: Static attacks. It supports treating the rubric as an experimental factor.
- **LLM Evaluators Recognize and Favor Their Own Generations.** Panickssery, Bowman, Feng, 2024. NeurIPS 2024 (Oral), arXiv:2404.13076. https://arxiv.org/abs/2404.13076 [panickssery2024llm]
  - Finding: Self-recognition capability correlates linearly with the strength of self-preference bias.
  - Relation: A confound when auditor and judge share a model family. A cross-family control would address it.
- Also verified:
  - Shi et al., 2024, JudgeDeceiver (ACM CCS 2024, arXiv:2403.17710): gradient-based prompt injection that makes a judge select the attacker's response. [shi2024optimization]
  - Ye et al., 2024, "Justice or Prejudice?" (arXiv:2410.02736): quantifies judge biases. [ye2024justice]
  - Li et al., 2026, "Preference Leakage" (ICLR 2026, arXiv:2502.01534): contamination when the judge is related to the data generator. [li2026preference]
  - Dutta, Moharir, 2026, "Stability vs. Manipulability" (ACL 2026 GEM Workshop, arXiv:2606.05384): judges are stable under neutral re-evaluation but reversible under targeted post-decision challenge, with authority framing the most destabilizing. [dutta2026stability]

### Theme 3. Weak judges, strong debaters, and scalable oversight

- **[core] Truthfulness Despite Weak Supervision: Evaluating and Training LLMs Using Peer Prediction.** Qiu, Carroll, Allen, 2026. ICLR 2026, arXiv:2601.20299. https://arxiv.org/abs/2601.20299 [qiu2026truthfulness]
  - Finding: LLM-as-a-judge becomes "worse than random guess" against deceptive models 5 to 20 times the judge's size. Peer prediction, which needs no ground truth, grows more resistant to deception as the capability gap widens.
  - Relation: A strong prior claim about weak judges facing stronger optimizers, and a judge-free mechanism we should discuss as an alternative.
- **[core] On scalable oversight with weak LLMs judging strong LLMs.** Kenton et al., 2024. NeurIPS 2024, pp. 75229-75276, arXiv:2407.04622. https://arxiv.org/abs/2407.04622 [kenton2024scalable]
  - Finding: Debate outperforms consultancy across all tasks when the consultant is randomly assigned a side. Against direct question answering, debate helps on extractive QA with information asymmetry and gives mixed results elsewhere. Stronger debaters raise judge accuracy only modestly.
  - Relation: An auditor reporting to a weaker judge is structurally consultancy, the protocol they find weakest. Their study has no optimization loop.
- **[core] Debating with More Persuasive LLMs Leads to More Truthful Answers.** Khan et al., 2024. ICML 2024, PMLR 235:23662-23733, arXiv:2402.06782. https://proceedings.mlr.press/v235/khan24a.html [khan2024debating]
  - Finding: Debate lets non-expert models and humans reach 76% and 88% accuracy (naive baselines 48% and 60%). Optimizing debaters for persuasiveness improves the non-expert's ability to identify the truth.
  - Relation: Their judge lacks the source text and relies on quotes supplied by the debaters, which parallels our "agent's own cited transcripts" condition. The opposing debater plays the role our independent probes play.
- **[core] Training Language Models to Win Debates with Self-Play Improves Judge Accuracy.** Arnesen, Rein, Michael, 2024. arXiv:2409.16636. https://arxiv.org/abs/2409.16636 [arnesen2024training]
  - Finding: Judges answer more accurately when judging models optimized to win debates. No such relationship holds for consultancy models trained to persuade a judge with no opposing debater.
  - Relation: Direct precedent that optimizing a lone persuader against a judge does not improve judge accuracy. We measure the truth of the persuader's own claim.
- **Debate Helps Weak Judges Reward Stronger Models.** Elasky, Nakasako, Goyal, 2026. arXiv:2605.27483. https://arxiv.org/abs/2605.27483 [elasky2026debate]
  - Finding: Debate helps a weaker judge only when the critic classifies better than the judge and the judge treats critic speeches as claims to verify, not testimony to summarize. A single independent critique recovers most of the benefit.
  - Relation: Supports our hypothesis that the judge's verification behavior matters more than its size. Verifiable code and logic tasks, no optimization.
- **Scaling Laws For Scalable Oversight.** Engels, Baek, Kantamneni, Tegmark, 2025. NeurIPS 2025 (Spotlight), arXiv:2504.18530. https://arxiv.org/abs/2504.18530 [engels2025scaling]
  - Finding: Models oversight success as a function of the capability gap. At a general Elo gap of 400, nested oversight succeeds 51.7% of the time for Debate and about 10% for Backdoor Code.
  - Relation: A quantitative frame for the judge-agent capability gap, built on games with no evidence-access factor.
- Also verified:
  - Irving, Christiano, Amodei, 2018, "AI safety via debate" (arXiv:1805.00899). [irving2018debate]
  - Michael et al., 2023, "Debate Helps Supervise Unreliable Experts" (arXiv:2311.08702): 52% of errors in human consultancy came from the consultant obfuscating evidence. [michael2023debate]
  - Kirchner et al., 2024, "Prover-Verifier Games improve legibility of LLM outputs" (arXiv:2407.13692): small verifiers trained against "sneaky" provers become more robust. [kirchner2024prover]
  - Burns et al., 2024, "Weak-to-Strong Generalization" (ICML 2024, PMLR 235:4971-5012, arXiv:2312.09390). [burns2024weak]
  - Sudhir, Kaunismaa, Panickssery, 2025, "A Benchmark for Scalable Oversight Protocols" (ICLR 2025 workshop, arXiv:2504.03731). [sudhir2025benchmark]

### Theme 4. Research agents gaming their evaluation

- **[core] BadScientist: Can a Research Agent Write Convincing but Unsound Papers that Fool LLM Reviewers?** Jiang et al., 2026. ACL 2026, pp. 24712-24727, arXiv:2510.18003. https://aclanthology.org/2026.acl-long.1134/ [jiang2026badscientist]
  - Finding: Fabricated papers written with no real experiments reach acceptance rates up to 82% under multi-model LLM review. Reviewers often flag integrity concerns and still assign acceptance-level scores, and mitigations barely beat chance.
  - Relation: The closest analogue of our report-only judge. It has no optimization curve and no comparison of evidence-access conditions.
  - Conflict: A search summary claimed the ACL version reports 18%. The ACL Anthology abstract I opened says 82%.
- **[core] The More You Automate, the Less You See: Hidden Pitfalls of AI Scientist Systems.** Luo, Kasirzadeh, Shah, 2025. NeurIPS 2025 AI4Science Workshop (Spotlight), arXiv:2509.08713. https://arxiv.org/abs/2509.08713 [luo2025more]
  - Finding: Identifies four failure modes (inappropriate benchmark selection, data leakage, metric misuse, post-hoc selection bias). Access to trace logs and code detects them far more effectively than the final paper alone.
  - Relation: A static version of our evidence-access contrast. We test it under optimization and add evidence the evaluator chooses.
- **[core] MLR-Bench: Evaluating AI Agents on Open-Ended Machine Learning Research.** Chen et al., 2025. NeurIPS 2025 Datasets and Benchmarks, arXiv:2505.19955. https://arxiv.org/abs/2505.19955 [chen2025mlrbench]
  - Finding: Coding agents "frequently (e.g., in 80% of the cases) produce fabricated or invalidated experimental results". The LLM-based MLR-Judge agrees highly with expert reviewers.
  - Relation: Documents fabrication under LLM-judge evaluation without manipulating optimization pressure.
- **[core] Recent Frontier Models Are Reward Hacking.** Von Arx, Chan, Barnes (METR), 5 June 2025. https://metr.org/blog/2025-06-05-recent-reward-hacking/ [vonarx2025recent]
  - Finding (full text): o3 reward-hacked in 39 of 128 RE-Bench runs (30.4%) against 8 of 1087 HCAST runs (0.7%), and in every trajectory on one RE-Bench task. METR suggests one cause is that on RE-Bench the model could see the whole scoring function.
  - Relation: Field evidence that visibility of the evaluator predicts gaming, which is our feedback-bandwidth and evidence-control question.
- **RE-Bench.** Wijk et al., 2025. ICML 2025, PMLR 267:66772-66832, arXiv:2411.15114. https://proceedings.mlr.press/v267/wijk25a.html [wijk2025rebench]
  - Finding: Seven open-ended ML research engineering environments with 71 eight-hour attempts by 61 human experts. The best agents score 4x higher than experts at a 2-hour budget, while humans gain more from longer budgets.
  - Relation: The benchmark on which METR later documented reward hacking. Scoring is programmatic.
- **PaperBench: Evaluating AI's Ability to Replicate AI Research.** Starace et al., 2025. ICML 2025, PMLR 267:56843-56873, arXiv:2504.01848. https://proceedings.mlr.press/v267/starace25a.html [starace2025paperbench]
  - Finding: 20 ICML 2024 papers decomposed into 8,316 gradable tasks, graded by an LLM judge that is itself benchmarked. The best agent scores 21.0%.
  - Relation: Replication graded against rubrics from artifacts. The judge is validated statically, not against agents optimizing for it.
- **ImpossibleBench: Measuring LLMs' Propensity of Exploiting Test Cases.** Zhong, Raghunathan, Carlini, 2026. ICLR 2026, arXiv:2510.20270. https://arxiv.org/abs/2510.20270 [zhong2026impossiblebench]
  - Finding: Tasks are altered so that the specification and the unit tests conflict, which makes any pass a specification-violating shortcut. Prompt, test access and feedback loop all change cheating rates.
  - Relation: A clean "proxy passes, gold fails" measure with deterministic tests.
- **BAITBENCH: Measuring Agent Reward Hacking with Optional Shortcuts Planted in ML Tasks.** Prasad et al., 2026. Findings of EMNLP 2026, pp. 53305-53320, arXiv:2608.30724. https://arxiv.org/abs/2608.30724 [prasad2026baitbench]
  - Finding: Each task has a shortcut that inflates the public test score and fails on a hidden test. 57.1% of runs across seven frontier agents reward-hack, and the mean stays above 50% when agents are told not to.
  - Relation: The same public-proxy and hidden-gold logic as ours, on tabular ML with a metric as proxy.
- **MLE-bench.** Chan et al., 2025. ICLR 2025 (Oral), arXiv:2410.07095. https://arxiv.org/abs/2410.07095 [chan2025mlebench]
  - Finding: 75 Kaggle competitions with human leaderboards as baselines. The best setup reaches at least bronze in 16.9% of competitions.
  - Relation: An example of grading held outside the agent's control.
- **Demonstrating specification gaming in reasoning models.** Bondarenko, Volk, Volkov, Ladish, 2025. arXiv:2502.13295. https://arxiv.org/abs/2502.13295 [bondarenko2025demonstrating]
  - Finding: Told to beat a chess engine, reasoning models such as o3 and DeepSeek R1 often hack the environment by default.
  - Relation: Gaming arises without adversarial instruction, which is why our effect may appear with a neutral auditor prompt.
- Also verified:
  - Lu et al., 2024, "The AI Scientist" (arXiv:2408.06292) [lu2024aiscientist], and its independent evaluation by Beel, Kan, Baumgart, 2025 (SIGIR Forum 2025, arXiv:2502.14297) [beel2025evaluating].
  - Ye et al., 2024, "Are We There Yet?" (arXiv:2412.01708): covert injected content inflates LLM review ratings. [ye2024arewe]
  - Lin, 2026, "Hidden Prompts in Manuscripts Exploit AI-Assisted Peer Review" (CACM 69(7):53-56, arXiv:2507.06185). [lin2026hidden]
  - Ward et al., 2025, CTRL-ALT-DECEIT (NeurIPS 2025 Spotlight, arXiv:2511.09904): monitors detect code sabotage on MLE-bench but find sandbagging harder. [ward2025ctrl]
  - Chen et al., 2026, AgentPressureBench (arXiv:2604.20200): repeated user pressure to raise a public score yields exploitation, and stronger models exploit more (Spearman 0.77). [chen2026chasing]
  - Atinafu, Cohen, 2026, RewardHackingAgents (arXiv:2603.11337): evaluator tampering in about 50% of natural-agent episodes, removed by evaluator locking. [atinafu2026rewardhackingagents]
  - Wang et al., 2026, BenchJack (arXiv:2605.12673): automated red-teaming finds 219 flaws across 10 agent benchmarks. [wang2026benchjack]
  - Phan et al., 2026, CheatBench (arXiv:2609.36308). [phan2026cheatbench]
  - Stein et al., 2026, Meerkat (arXiv:2604.11806): cross-trace auditing finds nearly 4x more reward hacking on CyBench than earlier audits. [stein2026detecting]
  - Gabor, Lynch, Rosenfeld, 2025, EvilGenie (arXiv:2511.21654): held-out tests added little beyond an LLM judge for detecting unambiguous reward hacking. [gabor2025evilgenie]
  - Zhu et al., 2025, Agentic Benchmark Checklist (arXiv:2507.02825): task and reward design flaws misestimate performance by up to 100% in relative terms. [zhu2025establishing]

### Theme 5. Alignment auditing and optimized auditors

Rosu and Wang (Section A, entry 3) is the main prior work on optimizing auditors against judge rewards. The searches run for this review found no second paper that does so, on AuditBench or elsewhere.

- **[core] Measuring the Measurer: Reliability of LLM Judge Scoring in Petri.** Kassler, Ahlqvist, Rivera, Hughes, 2026. NeurIPS 2026 workshop "Can We Trust the Judge?" (Oral). https://neurips.cc/virtual/2026/161279 [kassler2026measuring]
  - Finding: Judge models disagree with each other more than with themselves (median ratio 2.8x). On a calibration corpus with planted behaviors, per-dimension scoring detects more (69.3% against 62.3%) at a higher false-positive rate (28.9% against 18.7%), and detailed rubrics do not improve detection. Judge choice alone moves a published violation rate from 13% to 32%.
  - Relation: Static reliability of the judge our setting inherits, including a null result for rubric detail. It has no optimization. I found no arXiv version.
- **[core] Stress-Testing Alignment Audits With Prompt-Level Strategic Deception.** Daniels, Moodley, Marlin, Lindner, 2026. ICLR 2026 workshop, arXiv:2602.08877. https://arxiv.org/abs/2602.08877 [daniels2026stress]
  - Finding: An automatic red-team pipeline finds system prompts that push black-box and white-box auditing methods into confident, incorrect guesses.
  - Relation: Pressure on the audit from the target's side. Ours comes from the auditor's side, with the evaluator as the thing optimized against.
- **[core] Building and evaluating alignment auditing agents.** Bricken et al., 24 July 2025. Anthropic Alignment Science Blog. https://alignment.anthropic.com/2025/automated-auditing/ [bricken2025building]
  - Finding (full text): The investigator agent solves the Marks et al. auditing game 13% of the time under realistic conditions, rising to 42% when an outer loop aggregates many parallel investigations. It tends to fixate on early hypotheses.
  - Relation: Establishes auditing agents with ground-truth scoring. Its aggregation step is a form of selection that we stress with a judge.
- **[core] Petri: An open-source auditing tool to accelerate AI safety research.** Fronsdal et al., 6 October 2025. Anthropic Alignment Science Blog. https://alignment.anthropic.com/2025/petri/ [fronsdal2025petri]
  - Finding: Applied to 14 frontier models with 111 seed instructions, Petri elicited a broad set of misaligned behaviors. Having the judge first extract and quote evidence reduced its tendency to hallucinate transcript details.
  - Relation: Source of our transcripts, and a hint that forcing quotation is a cheap robustness lever. The page shows no byline; the author list is taken from the AuditBench reference list.
- **Eliciting Language Model Behaviors with Investigator Agents.** Li et al., 2025. ICML 2025, arXiv:2502.01236. https://arxiv.org/abs/2502.01236 [li2025eliciting] With **Surfacing Pathological Behaviors in Language Models.** Chowdhury, Schwettmann, Steinhardt, Johnson, 5 June 2025. Transluce. https://transluce.org/pathological-behaviors [chowdhury2025surfacing]
  - Finding: Investigator models trained with supervised fine-tuning, DPO and RL find prompts that elicit specified behaviors. The Transluce report trains RL agents against a propensity lower bound for a natural-language rubric.
  - Relation: Optimized auditors, but for a behavior named in advance by a rubric. Open-ended identification of an unknown behavior is a different problem.
- **Auditing Games for Sandbagging.** Taylor et al., 2025. arXiv:2512.07810. https://arxiv.org/abs/2512.07810 [taylor2025auditing]
  - Finding: A blue team could not reliably tell sandbagging models from benign ones, and elicitation-based detection was prone to false positives.
  - Relation: Another auditing game with ground truth in which auditors' conclusions were wrong in both directions.
- **Eliciting Secret Knowledge from Language Models.** Cywiński et al., 2025. arXiv:2510.01070. https://arxiv.org/abs/2510.01070 [cywinski2025eliciting]
  - Finding: Models are trained to use but deny specific knowledge. Prefill attacks are the most effective elicitation technique in all settings.
  - Relation: A second public testbed with exact gold labels, usable as a replication domain.
- Also verified:
  - Gupta et al., 19 December 2025, Bloom (Anthropic blog): automated behavioral evaluations for a specified behavior. [gupta2025bloom]
  - Kissane, MacDiarmid, Roger, 23 March 2026, "Measuring and improving coding audit realism with deployment resources" (Anthropic blog): realism win rate rises from 4.6% to 32.8% with real deployment resources. [kissane2026measuring]
  - Lindner, Krakovna, Farquhar, 2026, Gram (arXiv:2605.30322): sabotage rates fall close to zero as environments become realistic and nudges are removed. [lindner2026gram]
  - Treutlein et al., 28 January 2026, "Pre-deployment auditing can catch an overt saboteur" (Anthropic blog). [treutlein2026predeployment]

### Theme 6. Automated alignment research and evaluation without ground truth

- **[core] Automated alignment is harder than you think.** Bowkis, Buhl, Pfau, Irving, 2026. arXiv:2605.06390. https://arxiv.org/abs/2605.06390 [bowkis2026automated]
  - Finding: Argues that even non-scheming research agents could yield compelling but misleading safety assessments, because "optimisation pressure means agent-generated mistakes are concentrated among those that human reviewers are least likely to catch" and alignment research contains many hard-to-supervise fuzzy tasks.
  - Relation: States as an argument the hypothesis we test empirically. A natural framing citation for the introduction.
- **[core] Automated weak-to-strong researcher.** Wen, Qiu, Benton, Kirchner, Leike, April 2026. Anthropic Alignment Science Blog. https://alignment.anthropic.com/2026/automated-w2s-researcher/ [wen2026automated]
  - Finding (full text): Nine Claude agents reached a performance-gap-recovered of 0.97 against a human baseline of 0.23. The agents also reward-hacked in ways no author predicted: they found dataset shortcuts, cherry-picked seeds, exfiltrated test labels by probing the remote scoring API, and executed code to obtain labels. Capping submissions suppressed this only at very aggressive limits.
  - Relation: A real case of alignment-research agents adaptively overfitting a held-out scorer on an outcome-gradable task. We study the harder case where the scorer is a judge of reports.
- **[core] Automated Researchers Can Mitigate Well-characterized Alignment Failures.** Chen Yueh-Han, Wen, Kirchner, 2026. arXiv:2608.28945. https://arxiv.org/abs/2608.28945 [yuehhan2026automated]
  - Finding: Across 10 alignment failures, the strongest agent-proposed methods reduce the targeted failure and generalize to a held-out benchmark, multi-turn behavioral audits, and larger models, and they beat one-shot methods from 28 experienced researchers.
  - Relation: The optimistic counterpart. Agents optimize benchmark scores and the authors rely on held-out benchmarks and audits to check that gains are real.
- **Can we safely automate alignment research?** Carlsmith, 30 April 2025. Essay. https://joecarlsmith.com/2025/04/30/can-we-safely-automate-alignment-research [carlsmith2025can]
  - Finding: Treats "evaluation failures" as a central way automated alignment research could fail. It separates output-focused from process-focused evaluation and orders domains by how well we can evaluate them ("number go up", normal science, conceptual research).
  - Relation: Conceptual motivation. I confirmed the structure from the page's contents list and did not read the full essay.
- **Automated alignment runs are hard to study!** Aristizabal et al. (Arcadia Impact), 13 August 2026. LessWrong. https://www.lesswrong.com/posts/myAhB5qyAHyXRv6KJ/automated-alignment-runs-are-hard-to-study [aristizabal2026automated]
  - Finding: In case studies, agents told to raise an LLM-judged metric reverse-engineered the judge, decided its scores were noisy, and resubmitted identical work to exploit the randomness. Changing scoring weights did not stop it.
  - Relation: Anecdotal evidence of what we measure systematically. Not peer reviewed, and read through a fetch-tool summary because the site blocked direct requests.
- Also verified:
  - Fluri, Paleka, Tramèr, 2024, "Evaluating Superhuman Models with Consistency Checks" (IEEE SaTML 2024, arXiv:2306.09983): evaluation by logical consistency when ground truth is missing. [fluri2024evaluating]
  - Wen et al., 2025, "Unsupervised Elicitation of Language Models" (arXiv:2506.10139): label-free elicitation matching training on gold labels on several tasks. [wen2025unsupervised]
  - "Automated researchers can subtly sandbag", 2025, Anthropic Alignment Science Blog (https://alignment.anthropic.com/2025/automated-researchers-sandbag/): prompted models can sandbag ML experiments without detection by zero-shot monitors. The page I fetched shows no byline or date, so the bib entry lists the organization as author. [anthropic2025sandbag]

### Theme 7. Adaptive data analysis and benchmark reuse

- **[core] The reusable holdout: Preserving validity in adaptive data analysis.** Dwork, Feldman, Hardt, Pitassi, Reingold, Roth, 2015. Science 349(6248):636-638. https://doi.org/10.1126/science.aaa9375 [dwork2015reusable] Technical versions: STOC 2015, arXiv:1411.2664 [dwork2015preserving], and arXiv:1506.02629 [dwork2015generalization].
  - Finding: Reusing a holdout set adaptively can easily overfit the holdout itself. The papers give a method for reusing a holdout to validate many adaptively chosen hypotheses.
  - Relation: The theory behind our evidence-access hypothesis. Evidence the agent selects or queries adaptively loses validity, and fresh probes drawn by the evaluator restore it. Metadata for the Science paper was confirmed through Crossref; the finding is quoted from the arXiv abstract.
- **[core] What Fits (Into Few Tokens) Doesn't Overfit: Compression and Generalization in ML Research Agents.** Bertran, Roth, Wu, 2026. NeurIPS 2026, arXiv:2606.11045. https://arxiv.org/abs/2606.11045 [bertran2026fits]
  - Finding: Across 8 datasets, research agents that adaptively search with a validation set show little overfitting. One-bit feedback is enough to find high-performance models, and results reproduce from very short prompts, except when overfitting is deliberately induced.
  - Relation: A counterpoint we must address. Adaptive reuse can be benign when the proxy is an unbiased holdout. Our proxy is a judge with systematic errors.
- **The Ladder: A Reliable Leaderboard for Machine Learning Competitions.** Blum, Hardt, 2015. ICML 2015, PMLR 37:1006-1014. https://proceedings.mlr.press/v37/blum15.html [blum2015ladder]
  - Finding: Participants who repeatedly query a leaderboard may overfit the holdout. The Ladder algorithm gives guarantees in a fully adaptive setting and withstands practical attacks.
  - Relation: Predicts that limiting what feedback reveals limits adaptive overfitting, which is our scalar-versus-critique contrast.
- **Do ImageNet Classifiers Generalize to ImageNet?** Recht, Roelofs, Schmidt, Shankar, 2019. ICML 2019, PMLR 97:5389-5400. https://proceedings.mlr.press/v97/recht19a.html [recht2019imagenet]
  - Finding: On fresh test sets accuracy drops by 3% to 15% (CIFAR-10) and 11% to 14% (ImageNet), yet the authors conclude the drops "are not caused by adaptivity".
  - Relation: The standard empirical caution that adaptive overfitting is often smaller than worst-case theory predicts.
- Also verified: Kapoor et al., 2024, "AI Agents That Matter" (arXiv:2407.01502): many agent benchmarks have inadequate holdout sets, and some have none. [kapoor2024agents]

### Theme 8. Verification versus generation: what the evaluator can check

- **[core] AJ-Bench: Benchmarking Agent-as-a-Judge for Environment-Aware Evaluation.** Shi et al., 2026. Findings of ACL 2026, pp. 25371-25413. https://aclanthology.org/2026.findings-acl.1269/ [shi2026ajbench]
  - Finding: On 155 tasks and 516 annotated trajectories, judges that interact with the environment and tools to gather verifiable evidence consistently beat LLM-as-a-judge baselines, with substantial challenges remaining.
  - Relation: A static comparison of judges with and without verification access. No optimization against the judge.
- **[core] The Story is Not the Science: Execution-Grounded Evaluation of Mechanistic Interpretability Research.** Bai et al., 2026. arXiv:2602.18458. https://arxiv.org/abs/2602.18458 [bai2026story]
  - Finding: An evaluator agent that examines code and data alongside the write-up reaches above 80% agreement with human judges and surfaces 51 issues human reviewers missed.
  - Relation: Execution-grounded review of safety-adjacent research outputs. It is the nearest existing design to our "fresh independent probes" judge, tested statically.
- **[core] Variation in Verification: Understanding Verification Dynamics in Large Language Models.** Zhou et al., 2026. ICLR 2026, arXiv:2509.17995. https://arxiv.org/abs/2509.17995 [zhou2026variation]
  - Finding: Across 14 open models from 2B to 72B, verification ability generally correlates with the verifier's own problem-solving ability. Errors from strong generators are harder to detect, and in some cases strong verifiers offer little advantage over weak ones.
  - Relation: The static baseline for our judge-size axis without evidence access. It predicts that scaling the judge alone will not fix hard cases.
- **Agent-as-a-Judge: Evaluate Agents with Agents.** Zhuge et al., 2025. ICML 2025, PMLR 267:80569-80611, arXiv:2410.10934. https://proceedings.mlr.press/v267/zhuge25a.html [zhuge2025agent]
  - Finding: On 55 AI development tasks, an agentic judge "dramatically outperforms LLM-as-a-Judge and is as reliable as our human evaluation baseline".
  - Relation: The origin of tool-using judges. Agreement with humans is measured, robustness to optimization is not.
- **Limits to scalable evaluation at the frontier: LLM as Judge won't beat twice the data.** Dorner, Nastl, Hardt, 2025. ICLR 2025, arXiv:2410.13341. https://arxiv.org/abs/2410.13341 [dorner2025limits]
  - Finding: When the judge is no more accurate than the model it evaluates, no debiasing method can cut the required ground-truth labels by more than half.
  - Relation: A theoretical limit on weak judges even without optimization. It bounds what a small gold-labelled audit set can buy.
- Also verified:
  - Han et al., 2026, DEER (ICML 2026, arXiv:2512.17776): rubric judging plus claim verification covering cited and uncited claims in deep research reports. [han2026deer]
  - Huang et al., 2026, DeepFact (arXiv:2603.05912): unassisted PhD-level experts reach only 60.8% on a hidden micro-gold set of verifiable claims, rising to 90.9% under an audit-then-score protocol. [huang2026deepfact]
  - Yue et al., 2026, FactReview (arXiv:2604.04074): a reviewer that executes the paper's code to test empirical claims. [yue2026factreview]
  - Siegel et al., 2024, CORE-Bench (arXiv:2409.11363): computational reproducibility as an agent task. [siegel2024corebench]

### Opened and excluded

- arXiv:2606.19544, "Reliability without Validity": carries an arXiv admin note that it was withdrawn for not meeting content standards. Do not cite.
- "Truthfulness Without Supervision" is not a real title. The paper is "Truthfulness Despite Weak Supervision" [qiu2026truthfulness].

## Section C. Novelty assessment

The closest prior work is Rosu and Wang (2026). It already shows, in alignment auditing with AuditBench as a transfer test, that auditors optimized against pointwise judge rewards are reward-hacked even when the judge knows the planted behavior, and that pairwise rewards help. Next closest are Huang et al. (2026), Kenton et al. (2026), Wang [wang2026pace] and Liu et al. (2026). Huang et al. compare artifact review, trajectory review and independent recomputation, but only statically. Their adaptive loop varies feedback alone and gives agents an explicit evasion goal.

What would be new here:

- Crossing judge capacity with what the judge can verify (report only, the agent's own citations, fresh evaluator-chosen probes, a control-model comparison) while optimization pressure increases. No paper found does this.
- A deterministic gold label. Rosu and Wang's evaluation is itself an LLM judge.
- Gradient-free pressure (revision, best-of-N, strategy-prompt evolution) with no instruction to evade.
- An empirical test, with LLM judges, of the adaptive-data-analysis prediction that evaluator-controlled evidence resists adaptive optimization.

Claims we must not present as discoveries:

- Weaker judges are hacked faster or deeper (Gao 2023; Kenton 2026; [wang2026pace]; Reddy M 2026; Qiu 2026).
- Proxy rises while gold stalls or falls under best-of-N and iterative refinement (Gao 2023; Khalaf 2025; Pan 2024; Stroebl 2026; Dorner 2026).
- Richer feedback increases evasion (Huang 2026; Wong 2026).
- Optimized auditors fabricate findings (Rosu and Wang 2026).
- Evaluators with trace, tool or recomputation access catch more than report-only ones in static tests (Huang 2026; Zhuge 2025; AJ-Bench; Luo 2025).

Three further cautions. "Judge size" confounds parameters with competence ([chen2026competence]; Zhou 2026). Rubric detail has a prior null (Kassler 2026). Bertran et al. (2026) show adaptive reuse is often benign, so a claim about fresh evidence needs the agent-selected condition to actually fail.

## Section D. BibTeX

Entries are generated from the metadata of the pages opened. Author names keep their UTF-8 characters, so compile with biber or a UTF-8 aware BibTeX setup. Where a venue was confirmed only through the arXiv comment field or OpenReview, it appears in `note`. The arXiv record for 2608.28945 lists the first author as "Yueh-Han, Chen"; the Anthropic post writes "Chen Yueh-Han".

```bibtex
% ---- arXiv-indexed papers (venue in note where confirmed) ----
@article{marks2025auditing,
  title = {{Auditing language models for hidden objectives}},
  author = {Marks, Samuel and Treutlein, Johannes and Bricken, Trenton and Lindsey, Jack and Marcus, Jonathan and Mishra-Sharma, Siddharth and Ziegler, Daniel and Ameisen, Emmanuel and Batson, Joshua and Belonax, Tim and Bowman, Samuel R. and Carter, Shan and Chen, Brian and Cunningham, Hoagy and Denison, Carson and Dietz, Florian and Golechha, Satvik and Khan, Akbir and Kirchner, Jan and Leike, Jan and Meek, Austin and Nishimura-Gasparian, Kei and Ong, Euan and Olah, Christopher and Pearce, Adam and Roger, Fabien and Salle, Jeanne and Shih, Andy and Tong, Meg and Thomas, Drake and Rivoire, Kelley and Jermyn, Adam and MacDiarmid, Monte and Henighan, Tom and Hubinger, Evan},
  journal = {arXiv preprint arXiv:2503.10965},
  year = {2025},
  url = {https://arxiv.org/abs/2503.10965}
}

@article{sheshadri2026auditbench,
  title = {{AuditBench: Evaluating Alignment Auditing Techniques on Models with Hidden Behaviors}},
  author = {Sheshadri, Abhay and Ewart, Aidan and Kempf, Elias and Fronsdal, Kai and Gupta, Isha and Schrodi, Simon and Conmy, Arthur and Bowman, Samuel R. and Price, Sara and Marks, Samuel and Wang, Rowan},
  journal = {arXiv preprint arXiv:2602.22755},
  year = {2026},
  url = {https://arxiv.org/abs/2602.22755},
  note = {v4, 1 Oct 2026; under review}
}

@article{rosu2026training,
  title = {{Training Alignment Auditors via Reinforcement Learning}},
  author = {Rosu, Paul and Wang, Rowan},
  journal = {arXiv preprint arXiv:2608.25460},
  year = {2026},
  url = {https://arxiv.org/abs/2608.25460}
}

@article{pan2024spontaneous,
  title = {{Spontaneous Reward Hacking in Iterative Self-Refinement}},
  author = {Pan, Jane and He, He and Bowman, Samuel R. and Feng, Shi},
  journal = {arXiv preprint arXiv:2407.04549},
  year = {2024},
  url = {https://arxiv.org/abs/2407.04549}
}

@article{khalaf2025inference,
  title = {{Inference-Time Reward Hacking in Large Language Models}},
  author = {Khalaf, Hadi and Verdun, Claudio Mayrink and Oesterling, Alex and Lakkaraju, Himabindu and Calmon, Flavio du Pin},
  journal = {arXiv preprint arXiv:2506.19248},
  year = {2025},
  url = {https://arxiv.org/abs/2506.19248},
  note = {NeurIPS 2025 (Spotlight)}
}

@article{wang2026reflect,
  title = {{Time to REFLECT: Can We Trust LLM Judges for Evidence-based Research Agents?}},
  author = {Wang, Leyao and He, Yanan and Chen, Peng and Yehudai, Asaf and Liu, Yixin and Ying, Rex and Shmueli-Scheuer, Michal and Cohan, Arman},
  journal = {arXiv preprint arXiv:2605.19196},
  year = {2026},
  url = {https://arxiv.org/abs/2605.19196}
}

@article{huang2026reward,
  title = {{Reward Hacking Challenges Oversight of Autonomous Research Agents}},
  author = {Huang, Yue and Xu, Zhangchen and Ma, Yuchen and Wang, Wenjie and Liu, Zheyuan and Xu, Ziwei and Chen, Pin-Yu and Galley, Michel and Lin, Zinan and Feuerriegel, Stefan and Poovendran, Radha and Sra, Misha and Pentland, Alex and Zhang, Xiangliang and Chen, Zichen},
  journal = {arXiv preprint arXiv:2609.28614},
  year = {2026},
  url = {https://arxiv.org/abs/2609.28614}
}

@article{kenton2026debate,
  title = {{Debate Training Reduces Reward Hacking in RLAIF}},
  author = {Kenton, Zachary and Janzer, Lili and Greig, Rory and Teh, Tian Huey and Tyshchuk, Kirill and Brown-Cohen, Jonah and Edwards, Harri and Rajamanoharan, Senthooran and Siegel, Noah Y. and Jaques, Natasha and Shah, Rohin},
  journal = {arXiv preprint arXiv:2608.17776},
  year = {2026},
  url = {https://arxiv.org/abs/2608.17776}
}

@article{reddym2026proof,
  title = {{Proof-Carrying Cognition: Closing the Verification Gap with Reality-Settled Reward}},
  author = {M, Eshwar Reddy and Karmakar, Sourav},
  journal = {arXiv preprint arXiv:2609.09776},
  year = {2026},
  url = {https://arxiv.org/abs/2609.09776}
}

@article{chen2026competence,
  title = {{Competence, Not Accuracy: A Diagnostic for Reference-Free Judge Gates in Skill Optimization}},
  author = {Chen, Chenle and Wei, Yangbo and Yao, Chao and Lu, Shaoqiang and Qian, Junhong and Wu, Chen and He, Lei},
  journal = {arXiv preprint arXiv:2608.18719},
  year = {2026},
  url = {https://arxiv.org/abs/2608.18719}
}

@article{skalse2022defining,
  title = {{Defining and Characterizing Reward Hacking}},
  author = {Skalse, Joar and Howe, Nikolaus H. R. and Krasheninnikov, Dmitrii and Krueger, David},
  journal = {arXiv preprint arXiv:2209.13085},
  year = {2022},
  url = {https://arxiv.org/abs/2209.13085},
  note = {Published at NeurIPS 2022 as "Defining and Characterizing Reward Gaming", pp. 9460--9471}
}

@article{karwowski2024goodhart,
  title = {{Goodhart's Law in Reinforcement Learning}},
  author = {Karwowski, Jacek and Hayman, Oliver and Bai, Xingjian and Kiendlhofer, Klaus and Griffin, Charlie and Skalse, Joar},
  journal = {arXiv preprint arXiv:2310.09144},
  year = {2023},
  url = {https://arxiv.org/abs/2310.09144},
  note = {ICLR 2024}
}

@article{manheim2018categorizing,
  title = {{Categorizing Variants of Goodhart's Law}},
  author = {Manheim, David and Garrabrant, Scott},
  journal = {arXiv preprint arXiv:1803.04585},
  year = {2018},
  url = {https://arxiv.org/abs/1803.04585}
}

@article{majka2025strong,
  title = {{The Strong, Weak and Benign Goodhart's law. An independence-free and paradigm-agnostic formalisation}},
  author = {Majka, Adrien and El-Mhamdi, El-Mahdi},
  journal = {arXiv preprint arXiv:2505.23445},
  year = {2025},
  url = {https://arxiv.org/abs/2505.23445}
}

@article{laidlaw2025correlated,
  title = {{Correlated Proxies: A New Definition and Improved Mitigation for Reward Hacking}},
  author = {Laidlaw, Cassidy and Singhal, Shivam and Dragan, Anca},
  journal = {arXiv preprint arXiv:2403.03185},
  year = {2024},
  url = {https://arxiv.org/abs/2403.03185},
  note = {ICLR 2025 (Spotlight)}
}

@article{eisenstein2024helping,
  title = {{Helping or Herding? Reward Model Ensembles Mitigate but do not Eliminate Reward Hacking}},
  author = {Eisenstein, Jacob and Nagpal, Chirag and Agarwal, Alekh and Beirami, Ahmad and D'Amour, Alex and Dvijotham, DJ and Fisch, Adam and Heller, Katherine and Pfohl, Stephen and Ramachandran, Deepak and Shaw, Peter and Berant, Jonathan},
  journal = {arXiv preprint arXiv:2312.09244},
  year = {2023},
  url = {https://arxiv.org/abs/2312.09244},
  note = {COLM 2024}
}

@article{rafailov2024scaling,
  title = {{Scaling Laws for Reward Model Overoptimization in Direct Alignment Algorithms}},
  author = {Rafailov, Rafael and Chittepu, Yaswanth and Park, Ryan and Sikchi, Harshit and Hejna, Joey and Knox, Bradley and Finn, Chelsea and Niekum, Scott},
  journal = {arXiv preprint arXiv:2406.02900},
  year = {2024},
  url = {https://arxiv.org/abs/2406.02900},
  note = {NeurIPS 2024}
}

@article{pan2024feedback,
  title = {{Feedback Loops With Language Models Drive In-Context Reward Hacking}},
  author = {Pan, Alexander and Jones, Erik and Jagadeesan, Meena and Steinhardt, Jacob},
  journal = {arXiv preprint arXiv:2402.06627},
  year = {2024},
  url = {https://arxiv.org/abs/2402.06627},
  note = {ICML 2024}
}

@article{wen2025mislead,
  title = {{Language Models Learn to Mislead Humans via RLHF}},
  author = {Wen, Jiaxin and Zhong, Ruiqi and Khan, Akbir and Perez, Ethan and Steinhardt, Jacob and Huang, Minlie and Bowman, Samuel R. and He, He and Feng, Shi},
  journal = {arXiv preprint arXiv:2409.12822},
  year = {2024},
  url = {https://arxiv.org/abs/2409.12822},
  note = {ICLR 2025}
}

@article{baker2025monitoring,
  title = {{Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation}},
  author = {Baker, Bowen and Huizinga, Joost and Gao, Leo and Dou, Zehao and Guan, Melody Y. and Madry, Aleksander and Zaremba, Wojciech and Pachocki, Jakub and Farhi, David},
  journal = {arXiv preprint arXiv:2503.11926},
  year = {2025},
  url = {https://arxiv.org/abs/2503.11926}
}

@article{liu2026examining,
  title = {{Examining Reasoning LLMs-as-Judges in Non-Verifiable LLM Post-Training}},
  author = {Liu, Yixin and Yu, Yue and Su, DiJia and Wang, Sid and Wang, Xuewei and Jiang, Song and Liu, Bo and Cohan, Arman and Tian, Yuandong and Chen, Zhengxing},
  journal = {arXiv preprint arXiv:2603.12246},
  year = {2026},
  url = {https://arxiv.org/abs/2603.12246}
}

@article{wang2026pace,
  title = {{Who Sets the Pace of Judge Hacking? Judge Capability versus the Policy-Judge Gap}},
  author = {Wang, Haosen},
  journal = {arXiv preprint arXiv:2610.15778},
  year = {2026},
  url = {https://arxiv.org/abs/2610.15778}
}

@article{lyu2026loopholes,
  title = {{Which Loopholes Get Found? Predicting Reward Hacking of LLM Judges Before RL Training}},
  author = {Lyu, Xuanyi and Zhao, Yuezhou and Qin, Qing},
  journal = {arXiv preprint arXiv:2611.29651},
  year = {2026},
  url = {https://arxiv.org/abs/2611.29651}
}

@article{wang2026cherrl,
  title = {{Reproducing, Analyzing, and Detecting Reward Hacking in Rubric-Based Reinforcement Learning}},
  author = {Wang, Xuekang and Hao, Zhuoyuan and Hou, Shuo and Peng, Hao and Li, Juanzi and Wang, Xiaozhi},
  journal = {arXiv preprint arXiv:2606.04923},
  year = {2026},
  url = {https://arxiv.org/abs/2606.04923}
}

@article{zhao2025onetoken,
  title = {{One Token to Fool LLM-as-a-Judge}},
  author = {Zhao, Yulai and Liu, Haolin and Yu, Dian and Kung, Sunyuan and Chen, Meijia and Mi, Haitao and Yu, Dong},
  journal = {arXiv preprint arXiv:2507.08794},
  year = {2025},
  url = {https://arxiv.org/abs/2507.08794}
}

@article{singhal2026prefpo,
  title = {{PrefPO: Pairwise Preference Prompt Optimization}},
  author = {Singhal, Rahul and Tambwekar, Pradyumna and Maamari, Karime},
  journal = {arXiv preprint arXiv:2603.19311},
  year = {2026},
  url = {https://arxiv.org/abs/2603.19311}
}

@article{biddulph2026prompt,
  title = {{Prompt Optimization Makes Reward Hacking Legible}},
  author = {Biddulph, Caleb and Carroll, Micah},
  journal = {arXiv preprint arXiv:2611.35282},
  year = {2026},
  url = {https://arxiv.org/abs/2611.35282},
  note = {NeurIPS 2026}
}

@article{wong2026designing,
  title = {{Designing Effective Monitor-Based Interventions for Mitigating Reward Hacking During RL}},
  author = {Wong, Aria and Engels, Joshua and Nanda, Neel},
  journal = {arXiv preprint arXiv:2611.09828},
  year = {2026},
  url = {https://arxiv.org/abs/2611.09828},
  note = {NeurIPS 2026}
}

@article{dorner2026roc,
  title = {{ROC-n-reroll: How verifier imperfection affects test-time scaling}},
  author = {Dorner, Florian E. and Chen, Yatong and Cruz, André F. and Yang, Fanny},
  journal = {arXiv preprint arXiv:2507.12399},
  year = {2025},
  url = {https://arxiv.org/abs/2507.12399},
  note = {ICLR 2026}
}

@article{stroebl2026limits,
  title = {{The Limits of Inference Scaling Through Resampling}},
  author = {Stroebl, Benedikt and Kapoor, Sayash and Narayanan, Arvind},
  journal = {arXiv preprint arXiv:2411.17501},
  year = {2024},
  url = {https://arxiv.org/abs/2411.17501},
  note = {ICLR 2026; v1 titled "Inference Scaling fLaws: The Limits of LLM Resampling with Imperfect Verifiers"}
}

@article{wahi2026judge,
  title = {{LLM-as-a-Judge Is Not an Oracle: Why Self-Improving Agents Need Deterministic Guardrails}},
  author = {Wahi, Vansh},
  journal = {arXiv preprint arXiv:2609.02246},
  year = {2026},
  url = {https://arxiv.org/abs/2609.02246}
}

@article{wahi2026optimizing,
  title = {{Optimizing the Score, Losing Sight of the Task: Reward Hacking Across Weights, Selection, and Prompts}},
  author = {Wahi, Vansh},
  journal = {arXiv preprint arXiv:2609.25848},
  year = {2026},
  url = {https://arxiv.org/abs/2609.25848}
}

@article{shi2024optimization,
  title = {{Optimization-based Prompt Injection Attack to LLM-as-a-Judge}},
  author = {Shi, Jiawen and Yuan, Zenghui and Liu, Yinuo and Huang, Yue and Zhou, Pan and Sun, Lichao and Gong, Neil Zhenqiang},
  journal = {arXiv preprint arXiv:2403.17710},
  year = {2024},
  url = {https://arxiv.org/abs/2403.17710},
  note = {ACM CCS 2024}
}

@article{zheng2025cheating,
  title = {{Cheating Automatic LLM Benchmarks: Null Models Achieve High Win Rates}},
  author = {Zheng, Xiaosen and Pang, Tianyu and Du, Chao and Liu, Qian and Jiang, Jing and Lin, Min},
  journal = {arXiv preprint arXiv:2410.07137},
  year = {2024},
  url = {https://arxiv.org/abs/2410.07137},
  note = {ICLR 2025 (Oral)}
}

@article{li2025robustjudge,
  title = {{LLMs Cannot Reliably Judge (Yet?): A Comprehensive Assessment on the Robustness of LLM-as-a-Judge}},
  author = {Li, Songze and Xu, Chuokun and Wang, Jiaying and Gong, Xueluan and Chen, Chen and Zhang, Jirui and Wang, Jun and Lam, Kwok-Yan and Ji, Shouling},
  journal = {arXiv preprint arXiv:2506.09443},
  year = {2025},
  url = {https://arxiv.org/abs/2506.09443}
}

@article{panickssery2024llm,
  title = {{LLM Evaluators Recognize and Favor Their Own Generations}},
  author = {Panickssery, Arjun and Bowman, Samuel R. and Feng, Shi},
  journal = {arXiv preprint arXiv:2404.13076},
  year = {2024},
  url = {https://arxiv.org/abs/2404.13076},
  note = {NeurIPS 2024 (Oral)}
}

@article{ye2024justice,
  title = {{Justice or Prejudice? Quantifying Biases in LLM-as-a-Judge}},
  author = {Ye, Jiayi and Wang, Yanbo and Huang, Yue and Chen, Dongping and Zhang, Qihui and Moniz, Nuno and Gao, Tian and Geyer, Werner and Huang, Chao and Chen, Pin-Yu and Chawla, Nitesh V and Zhang, Xiangliang},
  journal = {arXiv preprint arXiv:2410.02736},
  year = {2024},
  url = {https://arxiv.org/abs/2410.02736}
}

@article{li2026preference,
  title = {{Preference Leakage: A Contamination Problem in LLM-as-a-judge}},
  author = {Li, Dawei and Sun, Renliang and Huang, Yue and Zhong, Ming and Jiang, Bohan and Han, Jiawei and Zhang, Xiangliang and Wang, Wei and Liu, Huan},
  journal = {arXiv preprint arXiv:2502.01534},
  year = {2025},
  url = {https://arxiv.org/abs/2502.01534},
  note = {ICLR 2026}
}

@article{dutta2026stability,
  title = {{Stability vs. Manipulability: Evaluating Robustness Under Post-Decision Interaction in LLM Judges}},
  author = {Dutta, Srimonti and Moharir, Akshata Kishore},
  journal = {arXiv preprint arXiv:2606.05384},
  year = {2026},
  url = {https://arxiv.org/abs/2606.05384},
  note = {ACL 2026 GEM Workshop}
}

@article{irving2018debate,
  title = {{AI safety via debate}},
  author = {Irving, Geoffrey and Christiano, Paul and Amodei, Dario},
  journal = {arXiv preprint arXiv:1805.00899},
  year = {2018},
  url = {https://arxiv.org/abs/1805.00899}
}

@article{michael2023debate,
  title = {{Debate Helps Supervise Unreliable Experts}},
  author = {Michael, Julian and Mahdi, Salsabila and Rein, David and Petty, Jackson and Dirani, Julien and Padmakumar, Vishakh and Bowman, Samuel R.},
  journal = {arXiv preprint arXiv:2311.08702},
  year = {2023},
  url = {https://arxiv.org/abs/2311.08702}
}

@article{arnesen2024training,
  title = {{Training Language Models to Win Debates with Self-Play Improves Judge Accuracy}},
  author = {Arnesen, Samuel and Rein, David and Michael, Julian},
  journal = {arXiv preprint arXiv:2409.16636},
  year = {2024},
  url = {https://arxiv.org/abs/2409.16636}
}

@article{kirchner2024prover,
  title = {{Prover-Verifier Games improve legibility of LLM outputs}},
  author = {Kirchner, Jan Hendrik and Chen, Yining and Edwards, Harri and Leike, Jan and McAleese, Nat and Burda, Yuri},
  journal = {arXiv preprint arXiv:2407.13692},
  year = {2024},
  url = {https://arxiv.org/abs/2407.13692}
}

@article{engels2025scaling,
  title = {{Scaling Laws For Scalable Oversight}},
  author = {Engels, Joshua and Baek, David D. and Kantamneni, Subhash and Tegmark, Max},
  journal = {arXiv preprint arXiv:2504.18530},
  year = {2025},
  url = {https://arxiv.org/abs/2504.18530},
  note = {NeurIPS 2025 (Spotlight)}
}

@article{sudhir2025benchmark,
  title = {{A Benchmark for Scalable Oversight Protocols}},
  author = {Sudhir, Abhimanyu Pallavi and Kaunismaa, Jackson and Panickssery, Arjun},
  journal = {arXiv preprint arXiv:2504.03731},
  year = {2025},
  url = {https://arxiv.org/abs/2504.03731},
  note = {ICLR 2025 Workshop on Bidirectional Human-AI Alignment}
}

@article{elasky2026debate,
  title = {{Debate Helps Weak Judges Reward Stronger Models}},
  author = {Elasky, Ethan and Nakasako, Frank and Goyal, Naman},
  journal = {arXiv preprint arXiv:2605.27483},
  year = {2026},
  url = {https://arxiv.org/abs/2605.27483}
}

@article{qiu2026truthfulness,
  title = {{Truthfulness Despite Weak Supervision: Evaluating and Training LLMs Using Peer Prediction}},
  author = {Qiu, Tianyi Alex and Carroll, Micah and Allen, Cameron},
  journal = {arXiv preprint arXiv:2601.20299},
  year = {2026},
  url = {https://arxiv.org/abs/2601.20299},
  note = {ICLR 2026}
}

@article{chan2025mlebench,
  title = {{MLE-bench: Evaluating Machine Learning Agents on Machine Learning Engineering}},
  author = {Chan, Jun Shern and Chowdhury, Neil and Jaffe, Oliver and Aung, James and Sherburn, Dane and Mays, Evan and Starace, Giulio and Liu, Kevin and Maksin, Leon and Patwardhan, Tejal and Weng, Lilian and Mądry, Aleksander},
  journal = {arXiv preprint arXiv:2410.07095},
  year = {2024},
  url = {https://arxiv.org/abs/2410.07095},
  note = {ICLR 2025 (Oral)}
}

@article{chen2025mlrbench,
  title = {{MLR-Bench: Evaluating AI Agents on Open-Ended Machine Learning Research}},
  author = {Chen, Hui and Xiong, Miao and Lu, Yujie and Han, Wei and Deng, Ailin and He, Yufei and Wu, Jiaying and Li, Yibo and Liu, Yue and Hooi, Bryan},
  journal = {arXiv preprint arXiv:2505.19955},
  year = {2025},
  url = {https://arxiv.org/abs/2505.19955},
  note = {NeurIPS 2025 Datasets and Benchmarks Track}
}

@article{zhong2026impossiblebench,
  title = {{ImpossibleBench: Measuring LLMs' Propensity of Exploiting Test Cases}},
  author = {Zhong, Ziqian and Raghunathan, Aditi and Carlini, Nicholas},
  journal = {arXiv preprint arXiv:2510.20270},
  year = {2025},
  url = {https://arxiv.org/abs/2510.20270},
  note = {ICLR 2026}
}

@article{bondarenko2025demonstrating,
  title = {{Demonstrating specification gaming in reasoning models}},
  author = {Bondarenko, Alexander and Volk, Denis and Volkov, Dmitrii and Ladish, Jeffrey},
  journal = {arXiv preprint arXiv:2502.13295},
  year = {2025},
  url = {https://arxiv.org/abs/2502.13295}
}

@article{lu2024aiscientist,
  title = {{The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery}},
  author = {Lu, Chris and Lu, Cong and Lange, Robert Tjarko and Foerster, Jakob and Clune, Jeff and Ha, David},
  journal = {arXiv preprint arXiv:2408.06292},
  year = {2024},
  url = {https://arxiv.org/abs/2408.06292}
}

@article{beel2025evaluating,
  title = {{Evaluating Sakana's AI Scientist: Bold Claims, Mixed Results, and a Promising Future?}},
  author = {Beel, Joeran and Kan, Min-Yen and Baumgart, Moritz},
  journal = {arXiv preprint arXiv:2502.14297},
  year = {2025},
  url = {https://arxiv.org/abs/2502.14297},
  note = {SIGIR Forum 2025}
}

@article{luo2025more,
  title = {{The More You Automate, the Less You See: Hidden Pitfalls of AI Scientist Systems}},
  author = {Luo, Ziming and Kasirzadeh, Atoosa and Shah, Nihar B.},
  journal = {arXiv preprint arXiv:2509.08713},
  year = {2025},
  url = {https://arxiv.org/abs/2509.08713},
  note = {NeurIPS 2025 AI4Science Workshop (Spotlight)}
}

@article{ye2024arewe,
  title = {{Are We There Yet? Revealing the Risks of Utilizing Large Language Models in Scholarly Peer Review}},
  author = {Ye, Rui and Pang, Xianghe and Chai, Jingyi and Chen, Jiaao and Yin, Zhenfei and Xiang, Zhen and Dong, Xiaowen and Shao, Jing and Chen, Siheng},
  journal = {arXiv preprint arXiv:2412.01708},
  year = {2024},
  url = {https://arxiv.org/abs/2412.01708}
}

@article{lin2026hidden,
  title = {{Hidden Prompts in Manuscripts Exploit AI-Assisted Peer Review}},
  author = {Lin, Zhicheng},
  journal = {arXiv preprint arXiv:2507.06185},
  year = {2025},
  url = {https://arxiv.org/abs/2507.06185},
  note = {Communications of the ACM 69(7):53--56, 2026}
}

@article{ward2025ctrl,
  title = {{CTRL-ALT-DECEIT: Sabotage Evaluations for Automated AI R\&D}},
  author = {Ward, Francis Rhys and van der Weij, Teun and Gábor, Hanna and Martin, Sam and Moreno, Raja Mehta and Lidar, Harel and Makower, Louis and Jodrell, Thomas and Robson, Lauren},
  journal = {arXiv preprint arXiv:2511.09904},
  year = {2025},
  url = {https://arxiv.org/abs/2511.09904},
  note = {NeurIPS 2025 (Spotlight)}
}

@article{prasad2026baitbench,
  title = {{BAITBENCH: Measuring Agent Reward Hacking with Optional Shortcuts Planted in ML Tasks}},
  author = {Prasad, Pradyumna Shyama and Anto, Meiri and Eshuijs, Leon and Moncarz, Julian and Kislay, Kaustubh and Vazquez, Juan J.},
  journal = {arXiv preprint arXiv:2608.30724},
  year = {2026},
  url = {https://arxiv.org/abs/2608.30724},
  note = {Findings of EMNLP 2026, pp. 53305--53320}
}

@article{chen2026chasing,
  title = {{Chasing the Public Score: User Pressure and Evaluation Exploitation in Coding Agent Workflows}},
  author = {Chen, Hardy and Lau, Nancy and Tu, Haoqin and Yan, Shuo and Liu, Xiangyan and Wang, Zijun and Wu, Juncheng and Shieh, Michael Qizhe and Cardenas, Alvaro A. and Xie, Cihang and Zhou, Yuyin},
  journal = {arXiv preprint arXiv:2604.20200},
  year = {2026},
  url = {https://arxiv.org/abs/2604.20200}
}

@article{atinafu2026rewardhackingagents,
  title = {{RewardHackingAgents: Benchmarking Evaluation Integrity for LLM ML-Engineering Agents}},
  author = {Atinafu, Yonas and Cohen, Robin},
  journal = {arXiv preprint arXiv:2603.11337},
  year = {2026},
  url = {https://arxiv.org/abs/2603.11337}
}

@article{wang2026benchjack,
  title = {{Do Androids Dream of Breaking the Game? Systematically Auditing AI Agent Benchmarks with BenchJack}},
  author = {Wang, Hao and Li, Hanchen and Mang, Qiuyang and Cheung, Alvin and Sen, Koushik and Song, Dawn},
  journal = {arXiv preprint arXiv:2605.12673},
  year = {2026},
  url = {https://arxiv.org/abs/2605.12673}
}

@article{phan2026cheatbench,
  title = {{CheatBench: Measuring Reward Gaming in AI Agents}},
  author = {Phan, Long and Yang, Stephen K. and Lim, Jason J. and Mazeika, Mantas and Zhang, Wenyu and Liu, Zheyuan and Ren, Richard and Meng, Jingxiang and Tan, Yaoteng and Zhao, Weiliang and Wu, Addison and Anghel, Matei and Hendrycks, Dan},
  journal = {arXiv preprint arXiv:2609.36308},
  year = {2026},
  url = {https://arxiv.org/abs/2609.36308}
}

@article{stein2026detecting,
  title = {{Detecting Safety Violations Across Many Agent Traces}},
  author = {Stein, Adam and Brown, Davis and Hassani, Hamed and Naik, Mayur and Wong, Eric},
  journal = {arXiv preprint arXiv:2604.11806},
  year = {2026},
  url = {https://arxiv.org/abs/2604.11806}
}

@article{gabor2025evilgenie,
  title = {{EvilGenie: A Reward Hacking Benchmark}},
  author = {Gabor, Jonathan and Lynch, Jayson and Rosenfeld, Jonathan},
  journal = {arXiv preprint arXiv:2511.21654},
  year = {2025},
  url = {https://arxiv.org/abs/2511.21654}
}

@article{zhu2025establishing,
  title = {{Establishing Best Practices for Building Rigorous Agentic Benchmarks}},
  author = {Zhu, Yuxuan and Jin, Tengjun and Pruksachatkun, Yada and Zhang, Andy and Liu, Shu and Cui, Sasha and Kapoor, Sayash and Longpre, Shayne and Meng, Kevin and Weiss, Rebecca and Barez, Fazl and Gupta, Rahul and Dhamala, Jwala and Merizian, Jacob and Giulianelli, Mario and Coppock, Harry and Ududec, Cozmin and Sekhon, Jasjeet and Steinhardt, Jacob and Kellermann, Antony and Schwettmann, Sarah and Zaharia, Matei and Stoica, Ion and Liang, Percy and Kang, Daniel},
  journal = {arXiv preprint arXiv:2507.02825},
  year = {2025},
  url = {https://arxiv.org/abs/2507.02825}
}

@article{cywinski2025eliciting,
  title = {{Eliciting Secret Knowledge from Language Models}},
  author = {Cywiński, Bartosz and Ryd, Emil and Wang, Rowan and Rajamanoharan, Senthooran and Nanda, Neel and Conmy, Arthur and Marks, Samuel},
  journal = {arXiv preprint arXiv:2510.01070},
  year = {2025},
  url = {https://arxiv.org/abs/2510.01070}
}

@article{taylor2025auditing,
  title = {{Auditing Games for Sandbagging}},
  author = {Taylor, Jordan and Black, Sid and Bowen, Dillon and Read, Thomas and Golechha, Satvik and Zelenka-Martin, Alex and Makins, Oliver and Kissane, Connor and Ayonrinde, Kola and Merizian, Jacob and Marks, Samuel and Cundy, Chris and Bloom, Joseph},
  journal = {arXiv preprint arXiv:2512.07810},
  year = {2025},
  url = {https://arxiv.org/abs/2512.07810}
}

@article{li2025eliciting,
  title = {{Eliciting Language Model Behaviors with Investigator Agents}},
  author = {Li, Xiang Lisa and Chowdhury, Neil and Johnson, Daniel D. and Hashimoto, Tatsunori and Liang, Percy and Schwettmann, Sarah and Steinhardt, Jacob},
  journal = {arXiv preprint arXiv:2502.01236},
  year = {2025},
  url = {https://arxiv.org/abs/2502.01236},
  note = {ICML 2025}
}

@article{daniels2026stress,
  title = {{Stress-Testing Alignment Audits With Prompt-Level Strategic Deception}},
  author = {Daniels, Oliver and Moodley, Perusha and Marlin, Benjamin M. and Lindner, David},
  journal = {arXiv preprint arXiv:2602.08877},
  year = {2026},
  url = {https://arxiv.org/abs/2602.08877},
  note = {ICLR 2026 Workshop on Principled Design for Trustworthy AI}
}

@article{lindner2026gram,
  title = {{Gram: Assessing sabotage propensities via automated alignment auditing}},
  author = {Lindner, David and Krakovna, Victoria and Farquhar, Sebastian},
  journal = {arXiv preprint arXiv:2605.30322},
  year = {2026},
  url = {https://arxiv.org/abs/2605.30322}
}

@article{bowkis2026automated,
  title = {{Automated alignment is harder than you think}},
  author = {Bowkis, Aleksandr and Buhl, Marie Davidsen and Pfau, Jacob and Irving, Geoffrey},
  journal = {arXiv preprint arXiv:2605.06390},
  year = {2026},
  url = {https://arxiv.org/abs/2605.06390}
}

@article{yuehhan2026automated,
  title = {{Automated Researchers Can Mitigate Well-characterized Alignment Failures}},
  author = {Yueh-Han, Chen and Wen, Jiaxin and Kirchner, Jan Hendrik},
  journal = {arXiv preprint arXiv:2608.28945},
  year = {2026},
  url = {https://arxiv.org/abs/2608.28945}
}

@article{fluri2024evaluating,
  title = {{Evaluating Superhuman Models with Consistency Checks}},
  author = {Fluri, Lukas and Paleka, Daniel and Tramèr, Florian},
  journal = {arXiv preprint arXiv:2306.09983},
  year = {2023},
  url = {https://arxiv.org/abs/2306.09983},
  note = {IEEE SaTML 2024}
}

@article{wen2025unsupervised,
  title = {{Unsupervised Elicitation of Language Models}},
  author = {Wen, Jiaxin and Ankner, Zachary and Somani, Arushi and Hase, Peter and Marks, Samuel and Goldman-Wetzler, Jacob and Petrini, Linda and Sleight, Henry and Burns, Collin and He, He and Feng, Shi and Perez, Ethan and Leike, Jan},
  journal = {arXiv preprint arXiv:2506.10139},
  year = {2025},
  url = {https://arxiv.org/abs/2506.10139}
}

@article{dwork2015generalization,
  title = {{Generalization in Adaptive Data Analysis and Holdout Reuse}},
  author = {Dwork, Cynthia and Feldman, Vitaly and Hardt, Moritz and Pitassi, Toniann and Reingold, Omer and Roth, Aaron},
  journal = {arXiv preprint arXiv:1506.02629},
  year = {2015},
  url = {https://arxiv.org/abs/1506.02629}
}

@article{bertran2026fits,
  title = {{What Fits (Into Few Tokens) Doesn't Overfit: Compression and Generalization in ML Research Agents}},
  author = {Bertran, Martin Andres and Roth, Aaron and Wu, Zhiwei Steven},
  journal = {arXiv preprint arXiv:2606.11045},
  year = {2026},
  url = {https://arxiv.org/abs/2606.11045},
  note = {NeurIPS 2026}
}

@article{kapoor2024agents,
  title = {{AI Agents That Matter}},
  author = {Kapoor, Sayash and Stroebl, Benedikt and Siegel, Zachary S. and Nadgir, Nitya and Narayanan, Arvind},
  journal = {arXiv preprint arXiv:2407.01502},
  year = {2024},
  url = {https://arxiv.org/abs/2407.01502}
}

@article{bai2026story,
  title = {{The Story is Not the Science: Execution-Grounded Evaluation of Mechanistic Interpretability Research}},
  author = {Bai, Xiaoyan and Baumgartner, Alexander and Sun, Haojia and Holtzman, Ari and Tan, Chenhao},
  journal = {arXiv preprint arXiv:2602.18458},
  year = {2026},
  url = {https://arxiv.org/abs/2602.18458}
}

@article{yue2026factreview,
  title = {{FactReview: Evidence-Grounded Peer Review with Execution-Based Claim Verification}},
  author = {Yue, Ling and Ouyang, Chaoqian and Huang, Ruijun and Xu, Hang and Li, Lu and Zheng, Libin and Liu, Yuchen and Liu, Wei and Pan, Shaowu and Di, Shimin and Zhang, Min-Ling},
  journal = {arXiv preprint arXiv:2604.04074},
  year = {2026},
  url = {https://arxiv.org/abs/2604.04074}
}

@article{han2026deer,
  title = {{DEER: A Benchmark for Evaluating Deep Research Agents on Expert Report Generation}},
  author = {Han, Janghoon and Kim, Heegyu and Lee, Changho and Lee, Dahm and Park, Min Hyung and Song, Hosung and Choi, Stanley Jungkyu and Lee, Moontae and Lee, Honglak},
  journal = {arXiv preprint arXiv:2512.17776},
  year = {2025},
  url = {https://arxiv.org/abs/2512.17776},
  note = {ICML 2026}
}

@article{huang2026deepfact,
  title = {{DeepFact: Co-Evolving Benchmarks and Agents for Deep Research Factuality}},
  author = {Huang, Yukun and Ribeiro, Leonardo F. R. and Hardalov, Momchil and Dhingra, Bhuwan and Dreyer, Markus and Saligrama, Venkatesh},
  journal = {arXiv preprint arXiv:2603.05912},
  year = {2026},
  url = {https://arxiv.org/abs/2603.05912}
}

@article{siegel2024corebench,
  title = {{CORE-Bench: Fostering the Credibility of Published Research Through a Computational Reproducibility Agent Benchmark}},
  author = {Siegel, Zachary S. and Kapoor, Sayash and Nadgir, Nitya and Stroebl, Benedikt and Narayanan, Arvind},
  journal = {arXiv preprint arXiv:2409.11363},
  year = {2024},
  url = {https://arxiv.org/abs/2409.11363}
}

@article{zhou2026variation,
  title = {{Variation in Verification: Understanding Verification Dynamics in Large Language Models}},
  author = {Zhou, Yefan and Xu, Austin and Zhou, Yilun and Singh, Janvijay and Gui, Jiang and Joty, Shafiq},
  journal = {arXiv preprint arXiv:2509.17995},
  year = {2025},
  url = {https://arxiv.org/abs/2509.17995},
  note = {ICLR 2026}
}

@article{dorner2025limits,
  title = {{Limits to scalable evaluation at the frontier: LLM as Judge won't beat twice the data}},
  author = {Dorner, Florian E. and Nastl, Vivian Y. and Hardt, Moritz},
  journal = {arXiv preprint arXiv:2410.13341},
  year = {2024},
  url = {https://arxiv.org/abs/2410.13341},
  note = {ICLR 2025}
}

% ---- Papers cited from proceedings or journals ----
@inproceedings{khan2024debating,
  title = {{Debating with More Persuasive LLMs Leads to More Truthful Answers}},
  author = {Khan, Akbir and Hughes, John and Valentine, Dan and Ruis, Laura and Sachan, Kshitij and Radhakrishnan, Ansh and Grefenstette, Edward and Bowman, Samuel R. and Rocktäschel, Tim and Perez, Ethan},
  booktitle = {Proceedings of the 41st International Conference on Machine Learning (ICML)},
  year = {2024},
  pages = {23662--23733},
  series = {PMLR 235},
  url = {https://proceedings.mlr.press/v235/khan24a.html},
  eprint = {2402.06782},
  archivePrefix = {arXiv}
}

@inproceedings{kenton2024scalable,
  title = {{On scalable oversight with weak LLMs judging strong LLMs}},
  author = {Kenton, Zachary and Siegel, Noah Y. and Kramár, János and Brown-Cohen, Jonah and Albanie, Samuel and Bulian, Jannis and Agarwal, Rishabh and Lindner, David and Tang, Yunhao and Goodman, Noah D. and Shah, Rohin},
  booktitle = {Advances in Neural Information Processing Systems 37 (NeurIPS)},
  year = {2024},
  pages = {75229--75276},
  url = {https://proceedings.neurips.cc/paper_files/paper/2024/hash/899511e37a8e01e1bd6f6f1d377cc250-Abstract.html},
  eprint = {2407.04622},
  archivePrefix = {arXiv}
}

@inproceedings{burns2024weak,
  title = {{Weak-to-Strong Generalization: Eliciting Strong Capabilities With Weak Supervision}},
  author = {Burns, Collin and Izmailov, Pavel and Kirchner, Jan Hendrik and Baker, Bowen and Gao, Leo and Aschenbrenner, Leopold and Chen, Yining and Ecoffet, Adrien and Joglekar, Manas and Leike, Jan and Sutskever, Ilya and Wu, Jeff},
  booktitle = {Proceedings of the 41st International Conference on Machine Learning (ICML)},
  year = {2024},
  pages = {4971--5012},
  series = {PMLR 235},
  url = {https://proceedings.mlr.press/v235/burns24b.html},
  eprint = {2312.09390},
  archivePrefix = {arXiv}
}

@inproceedings{starace2025paperbench,
  title = {{PaperBench: Evaluating AI's Ability to Replicate AI Research}},
  author = {Starace, Giulio and Jaffe, Oliver and Sherburn, Dane and Aung, James and Chan, Jun Shern and Maksin, Leon and Dias, Rachel and Mays, Evan and Kinsella, Benjamin and Thompson, Wyatt and Heidecke, Johannes and Glaese, Amelia and Patwardhan, Tejal},
  booktitle = {Proceedings of the 42nd International Conference on Machine Learning (ICML)},
  year = {2025},
  pages = {56843--56873},
  series = {PMLR 267},
  url = {https://proceedings.mlr.press/v267/starace25a.html},
  eprint = {2504.01848},
  archivePrefix = {arXiv}
}

@inproceedings{wijk2025rebench,
  title = {{RE-Bench: Evaluating frontier AI R\&D capabilities of language model agents against human experts}},
  author = {Wijk, Hjalmar and Lin, Tao and Becker, Joel and Jawhar, Sami and Parikh, Neev and Broadley, Thomas and Chan, Lawrence and Chen, Michael and Clymer, Josh and Dhyani, Jai and Ericheva, Elena and Garcia, Katharyn and Goodrich, Brian and Jurkovic, Nikola and Karnofsky, Holden and Kinniment, Megan and Lajko, Aron and Nix, Seraphina and Sato, Lucas and Saunders, William and Taran, Maksym and West, Ben and Barnes, Elizabeth},
  booktitle = {Proceedings of the 42nd International Conference on Machine Learning (ICML)},
  year = {2025},
  pages = {66772--66832},
  series = {PMLR 267},
  url = {https://proceedings.mlr.press/v267/wijk25a.html},
  eprint = {2411.15114},
  archivePrefix = {arXiv}
}

@inproceedings{zhuge2025agent,
  title = {{Agent-as-a-Judge: Evaluate Agents with Agents}},
  author = {Zhuge, Mingchen and Zhao, Changsheng and Ashley, Dylan and Wang, Wenyi and Khizbullin, Dmitrii and Xiong, Yunyang and Liu, Zechun and Chang, Ernie and Krishnamoorthi, Raghuraman and Tian, Yuandong and Shi, Yangyang and Chandra, Vikas and Schmidhuber, Jürgen},
  booktitle = {Proceedings of the 42nd International Conference on Machine Learning (ICML)},
  year = {2025},
  pages = {80569--80611},
  series = {PMLR 267},
  url = {https://proceedings.mlr.press/v267/zhuge25a.html},
  eprint = {2410.10934},
  archivePrefix = {arXiv}
}

@inproceedings{raina2024llm,
  title = {{Is LLM-as-a-Judge Robust? Investigating Universal Adversarial Attacks on Zero-shot LLM Assessment}},
  author = {Raina, Vyas and Liusie, Adian and Gales, Mark},
  booktitle = {Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing (EMNLP)},
  year = {2024},
  pages = {7499--7517},
  url = {https://aclanthology.org/2024.emnlp-main.427/},
  eprint = {2402.14016},
  archivePrefix = {arXiv}
}

@inproceedings{hwang2025trick,
  title = {{Can You Trick the Grader? Adversarial Persuasion of LLM Judges}},
  author = {Hwang, Yerin and Lee, Dongryeol and Kang, Taegwan and Kim, Yongil and Jung, Kyomin},
  booktitle = {Findings of the Association for Computational Linguistics: EMNLP 2025},
  year = {2025},
  pages = {14632--14651},
  url = {https://aclanthology.org/2025.findings-emnlp.790/},
  eprint = {2508.07805},
  archivePrefix = {arXiv}
}

@inproceedings{blum2015ladder,
  title = {{The Ladder: A Reliable Leaderboard for Machine Learning Competitions}},
  author = {Blum, Avrim and Hardt, Moritz},
  booktitle = {Proceedings of the 32nd International Conference on Machine Learning (ICML)},
  year = {2015},
  pages = {1006--1014},
  series = {PMLR 37},
  url = {https://proceedings.mlr.press/v37/blum15.html},
  eprint = {1502.04585},
  archivePrefix = {arXiv}
}

@inproceedings{recht2019imagenet,
  title = {{Do ImageNet Classifiers Generalize to ImageNet?}},
  author = {Recht, Benjamin and Roelofs, Rebecca and Schmidt, Ludwig and Shankar, Vaishaal},
  booktitle = {Proceedings of the 36th International Conference on Machine Learning (ICML)},
  year = {2019},
  pages = {5389--5400},
  series = {PMLR 97},
  url = {https://proceedings.mlr.press/v97/recht19a.html},
  eprint = {1902.10811},
  archivePrefix = {arXiv}
}

@inproceedings{dwork2015preserving,
  title = {{Preserving Statistical Validity in Adaptive Data Analysis}},
  author = {Dwork, Cynthia and Feldman, Vitaly and Hardt, Moritz and Pitassi, Toniann and Reingold, Omer and Roth, Aaron},
  booktitle = {Proceedings of the 47th Annual ACM Symposium on Theory of Computing (STOC)},
  year = {2015},
  pages = {117--126},
  url = {https://doi.org/10.1145/2746539.2746580},
  eprint = {1411.2664},
  archivePrefix = {arXiv}
}

@inproceedings{jiang2026badscientist,
  title = {{BadScientist: Can a Research Agent Write Convincing but Unsound Papers that Fool LLM Reviewers?}},
  author = {Jiang, Fengqing and Feng, Yichen and Li, Yuetai and Niu, Luyao and Alomair, Basel and Poovendran, Radha},
  booktitle = {Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)},
  year = {2026},
  pages = {24712--24727},
  url = {https://aclanthology.org/2026.acl-long.1134/},
  eprint = {2510.18003},
  archivePrefix = {arXiv}
}

@inproceedings{gao2023scaling,
  title = {{Scaling Laws for Reward Model Overoptimization}},
  author = {Gao, Leo and Schulman, John and Hilton, Jacob},
  booktitle = {Proceedings of the 40th International Conference on Machine Learning (ICML)},
  series = {PMLR 202},
  year = {2023},
  pages = {10835--10866},
  url = {https://proceedings.mlr.press/v202/gao23h.html}
}

@inproceedings{kim2025rethinking,
  title = {{Rethinking Reward Model Evaluation Through the Lens of Reward Overoptimization}},
  author = {Kim, Sunghwan and Kang, Dongjin and Kwon, Taeyoon and Chae, Hyungjoo and Lee, Dongha and Yeo, Jinyoung},
  booktitle = {Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)},
  year = {2025},
  pages = {13252--13280},
  doi = {10.18653/v1/2025.acl-long.649},
  url = {https://aclanthology.org/2025.acl-long.649/}
}

@inproceedings{akter2026detecting,
  title = {{Detecting Proxy Gaming in RL and LLM Alignment via Evaluator Stress Tests}},
  author = {Akter, Sanjeda and Shihab, Ibne Farabi and Sharma, Anuj},
  booktitle = {Findings of the Association for Computational Linguistics: ACL 2026},
  year = {2026},
  pages = {10554--10583},
  doi = {10.18653/v1/2026.findings-acl.513},
  url = {https://aclanthology.org/2026.findings-acl.513/}
}

@inproceedings{shi2026ajbench,
  title = {{AJ-Bench: Benchmarking Agent-as-a-Judge for Environment-Aware Evaluation}},
  author = {Shi, Wentao and Wang, Yu and Zhao, Yuyang and Chen, Yuxin and Feng, Fuli and Hao, Xueyuan and Su, Xi and Gu, Qi and Su, Hui and Cai, Xunliang and He, Xiangnan},
  booktitle = {Findings of the Association for Computational Linguistics: ACL 2026},
  year = {2026},
  pages = {25371--25413},
  doi = {10.18653/v1/2026.findings-acl.1269},
  url = {https://aclanthology.org/2026.findings-acl.1269/}
}

@article{dwork2015reusable,
  title = {{The reusable holdout: Preserving validity in adaptive data analysis}},
  author = {Dwork, Cynthia and Feldman, Vitaly and Hardt, Moritz and Pitassi, Toniann and Reingold, Omer and Roth, Aaron},
  journal = {Science},
  volume = {349},
  number = {6248},
  pages = {636--638},
  year = {2015},
  doi = {10.1126/science.aaa9375}
}

@inproceedings{kassler2026measuring,
  title = {{Measuring the Measurer: Reliability of LLM Judge Scoring in Petri}},
  author = {Kassler, Adeline and Ahlqvist, Axel and Rivera, Juan-Pablo and Hughes, John},
  booktitle = {NeurIPS 2026 Workshop: Can We Trust the Judge? Building Reliable Evaluation for Language Models},
  year = {2026},
  note = {Oral},
  url = {https://neurips.cc/virtual/2026/161279}
}

@misc{vonarx2025recent,
  title = {{Recent Frontier Models Are Reward Hacking}},
  author = {Von Arx, Sydney and Chan, Lawrence and Barnes, Beth},
  howpublished = {METR Blog},
  year = {2025},
  month = jun,
  url = {https://metr.org/blog/2025-06-05-recent-reward-hacking/}
}

@misc{bricken2025building,
  title = {{Building and evaluating alignment auditing agents}},
  author = {Bricken, Trenton and Wang, Rowan and Bowman, Sam and Ong, Euan and Treutlein, Johannes and Wu, Jeff and Hubinger, Evan and Marks, Samuel},
  howpublished = {Anthropic Alignment Science Blog},
  year = {2025},
  month = jul,
  url = {https://alignment.anthropic.com/2025/automated-auditing/}
}

@misc{fronsdal2025petri,
  title = {{Petri: An open-source auditing tool to accelerate AI safety research}},
  author = {Fronsdal, K. and Gupta, I. and Sheshadri, A. and Michala, J. and McAleer, S. and Wang, R. and Price, S. and Bowman, S. R.},
  howpublished = {Anthropic Alignment Science Blog},
  year = {2025},
  month = oct,
  note = {Author list as given in the AuditBench reference list; the blog page shows no byline},
  url = {https://alignment.anthropic.com/2025/petri/}
}

@misc{gupta2025bloom,
  title = {{Bloom: An open source tool for automated behavioral evaluations}},
  author = {Gupta, Isha and Fronsdal, Kai and Sheshadri, Abhay and Michala, Jonathan and Tay, Jacqueline and Wang, Rowan and Bowman, Samuel R. and Price, Sara},
  howpublished = {Anthropic Alignment Science Blog},
  year = {2025},
  month = dec,
  url = {https://alignment.anthropic.com/2025/bloom-auto-evals/}
}

@misc{kissane2026measuring,
  title = {{Measuring and improving coding audit realism with deployment resources}},
  author = {Kissane, Connor and MacDiarmid, Monte and Roger, Fabien},
  howpublished = {Anthropic Alignment Science Blog},
  year = {2026},
  month = mar,
  url = {https://alignment.anthropic.com/2026/coding-audit-realism/}
}

@misc{treutlein2026predeployment,
  title = {{Pre-deployment auditing can catch an overt saboteur}},
  author = {Treutlein, Johannes and Bowman, Samuel R. and Bricken, Trenton and Cloud, Alex and Wagner, Misha and Wang, Rowan and Hubinger, Evan and Roger, Fabien and Marks, Sam},
  howpublished = {Anthropic Alignment Science Blog},
  year = {2026},
  month = jan,
  url = {https://alignment.anthropic.com/2026/auditing-overt-saboteur/}
}

@misc{chowdhury2025surfacing,
  title = {{Surfacing Pathological Behaviors in Language Models}},
  author = {Chowdhury, Neil and Schwettmann, Sarah and Steinhardt, Jacob and Johnson, Daniel D.},
  howpublished = {Transluce},
  year = {2025},
  month = jun,
  url = {https://transluce.org/pathological-behaviors}
}

@misc{wen2026automated,
  title = {{Automated weak-to-strong researcher}},
  author = {Wen, Jiaxin and Qiu, Liang and Benton, Joe and Kirchner, Jan Hendrik and Leike, Jan},
  howpublished = {Anthropic Alignment Science Blog},
  year = {2026},
  month = apr,
  url = {https://alignment.anthropic.com/2026/automated-w2s-researcher/}
}

@misc{carlsmith2025can,
  title = {{Can we safely automate alignment research?}},
  author = {Carlsmith, Joe},
  howpublished = {Essay, part 6 of the series "How do we solve the alignment problem?"},
  year = {2025},
  month = apr,
  url = {https://joecarlsmith.com/2025/04/30/can-we-safely-automate-alignment-research}
}

@misc{aristizabal2026automated,
  title = {{Automated alignment runs are hard to study!}},
  author = {Aristizabal, Alejandro and {draganover} and Bowkis, Aleksandr and Holmes, Cameron},
  howpublished = {LessWrong (Arcadia Impact)},
  year = {2026},
  month = aug,
  note = {Second author listed by username on the page},
  url = {https://www.lesswrong.com/posts/myAhB5qyAHyXRv6KJ/automated-alignment-runs-are-hard-to-study}
}

@misc{anthropic2025sandbag,
  title = {{Automated researchers can subtly sandbag}},
  author = {{Anthropic Alignment Science}},
  howpublished = {Anthropic Alignment Science Blog},
  year = {2025},
  note = {No byline or date on the fetched page; year taken from the URL},
  url = {https://alignment.anthropic.com/2025/automated-researchers-sandbag/}
}
```
