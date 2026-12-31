# Research gaps and future directions

**Team 21 · Fairness and bias in machine learning**  
Shakibul Islam Munna and Adnan Sami Asif · 30 studies · 2023–2026

[Illustrated report](research-gaps.pdf) · [Evidence by paper](paper-gap-map.csv) · [Survey overview](../README.md) · [Dataset and metric guide](../datasets-and-evaluation/README.md) · [Comparative analysis](../comparative-analysis/README.md)

**Main finding.** With FairRR on Adult, two scaling rules each flagged 57 of 100 splits. Ten splits changed status. Comparing the rules on each split reveals a difference the totals hide.

These eight questions synthesize the 30 selected studies. Each paper has one primary entry for traceability. The questions describe what the cited evidence leaves unresolved in a defined setting. They do not establish priority across the entire literature.

## Questions at a glance

| Unsolved question | Supporting paper IDs | Evidence or limitation | Possible next experiment |
| --- | --- | --- | --- |
| [G1 · Stability across data splits](#g1-stability-across-data-splits) — How often will changing the scaling rule reverse a fairness judgment on new test splits? | P12, P16, P21, P30 | On Adult, both scaling rules flagged 57 of 100 FairRR splits at a 0.005 limit, yet disagreed on 10 splits. | Repeat the paired comparison on new splits with a tolerance chosen in advance. |
| [G2 · Uncertain reference labels](#g2-uncertain-reference-labels) — When does a fairness method look better only because of the labels used to judge it? | P01, P13, P20, P29 | Voting rules change consensus labels. Changing the evaluation label can reverse an apparent accuracy trade-off. | Score the same predictions against recorded outcomes, noisy votes and independently checked labels. |
| [G3 · Reliability for similar applicants](#g3-reliability-for-similar-applicants) — Can a credit rule give equally reliable decisions across groups and treat similar applicants similarly? | P02, P23 | FICO studies measure group reliability and individual differences under different data constructions. | Use one simulated applicant pool and vary the individual bound under a fixed group reliability tolerance. |
| [G4 · Who gets deferred?](#g4-who-gets-deferred) — Can a smaller error gap hide a higher referral burden for one group at one site? | P06, P07, P08, P27 | Aggregate performance can hide a large local disparity. Filtering changes which people remain in the test set. | Compare global and local uncertainty cutoffs at the same overall coverage and report referrals per group. |
| [G5 · Bangla dialects and stereotypes](#g5-bangla-dialects-and-stereotypes) — Does the same prompt in different Bangla dialects elicit more stereotypes or more unrelated answers? | P03, P10, P11, P18, P24 | Dialect consistency and stereotype selection use different reference answers and denominators. | Compare matched regional items in standard Bangla, Chittagong and Tangail using two denominators. |
| [G6 · Language and downstream decisions](#g6-language-and-downstream-decisions) — Do improvements in how a model describes applicants change who gets shortlisted? | P04, P05, P15, P19, P22, P26 | Associations, text quality, occupation recognition and résumé judgments are distinct outcomes. | Use matched synthetic profiles and compare a text-only edit with an intervention before scoring. |
| [G7 · Representation and image quality](#g7-representation-and-image-quality) — When prompts balance who appears in images, does each group still get equally faithful depictions of the job? | P17, P25 | Prompt changes affect representation. Image fidelity and diversity can change independently of group frequency. | Pair explicit and indirect job prompts while holding language, model and random seed fixed within each pair. |
| [G8 · Thresholds and counterfactual consistency](#g8-thresholds-and-counterfactual-consistency) — Can one threshold policy reduce group error gaps without making predictions less stable on edited image pairs? | P09, P14, P28 | Edited-pair consistency, recall gaps and false positive gaps can move in different directions. | Choose cutoffs on validation data, then audit one common face attribute on original and edited test pairs. |

## Paired checks on the archived runs

The following calculations use the team’s saved test scores. The proposed studies in G1–G8 have yet to be run.

### FairRR on Adult

On Adult, both protocols used the same fitted model and the same test records within each seed. One standardized test features with test-batch statistics. The other used statistics fitted on training records. Both exceeded 0.005 on 57 of 100 splits. Only 52 flags coincided.

![Two scaling protocols flag 57 of 100 splits apiece at 0.005. Both flag 52, only the test-batch rule flags 5, only the training rule flags 5, and neither flags 38.](split-stability.png)

A flag means the absolute difference in positive prediction rates between groups (DDP) is strictly greater than the chosen limit. A limit of 0.005 equals 0.5 percentage points. These are exploratory thresholds chosen after seeing the results. They are separate from the model’s training target.

| DDP limit | Batch flags | Training flags | Both | Batch only | Training only | Disagree |
| --- | --- | --- | --- | --- | --- | --- |
| 0.005 | 57 | 57 | 52 | 5 | 5 | 10 |
| 0.010 | 25 | 22 | 22 | 3 | 0 | 3 |
| 0.015 | 7 | 7 | 6 | 1 | 1 | 2 |
| 0.020 | 2 | 3 | 2 | 0 | 1 | 1 |

At 0.005, the disagreement count is 5 + 5 = 10. The two totals coincide because changes in opposite directions cancel. At 0.010, three splits change status. The conclusion depends on the tolerance.

[Per-seed test results](../../paper-1/runs/adult-dp-20261225T145331929857Z/per_seed.csv) · [FairRR run protocol](../../paper-1/runs/adult-dp-20261225T145331929857Z/README.md) · [Paper, Table 1](https://proceedings.mlr.press/v238/john-ward24a/john-ward24a.pdf#page=6)

### FairSHAP on COMPAS by sex

On COMPAS, the primary protocol scaled numeric columns using the full dataset. The training-only check repeated matching, attribution and fitting in each fold. The mean changes in the equal opportunity gap (EO) and precision gap (PQP) switched sign. The design cannot isolate which step caused the change.

Within each fold, subtract the baseline score from the FairSHAP score. Then average the five differences for each protocol. All four measures use the 0–1 scale. A negative change means the gap or risk decreased. DR measures sensitivity to switching the sex field. DP compares positive prediction rates, EO compares recall and PQP compares precision. The last two columns give the count and IDs of folds where the two changes have opposite signs.

| Measure | Primary mean change | Training-only mean change | Opposite sign | Folds |
| --- | --- | --- | --- | --- |
| DR | −0.024249 | −0.022302 | 0 / 5 | None |
| DP | −0.009934 | −0.008477 | 2 / 5 | 3, 4 |
| EO | −0.016247 | +0.003630 | 2 / 5 | 2, 3 |
| PQP | −0.020491 | +0.008250 | 2 / 5 | 2, 3 |

For DP, the mean improvement survives both protocols even though two folds change direction. For EO and PQP, the sign also changes at the level of the mean. The splits and folds reuse records, so these are descriptive counts. They are not independent trials or estimates of deployment risk. Neither comparison is a new training run.

[Per-fold test results](../../paper-2/runs/compas-sex-20261228T183733008571Z/per_fold.csv) · [FairSHAP run protocol](../../paper-2/runs/compas-sex-20261228T183733008571Z/README.md) · [Paper, Table 1](https://raw.githubusercontent.com/mlresearch/v300/main/assets/zhu26b/zhu26b.pdf#page=7)

### Recompute the checks

Run the following from the repository root with Python 3.9 or later. The [script](check_stability.py) reads the two archived CSV files, checks the pairing and prints the affected seed and fold IDs. It uses the Python standard library and writes no files.

~~~bash
python3 survey/research-gaps/check_stability.py
~~~

## Evidence and proposed studies

### G1 Stability across data splits

**How often will changing the scaling rule reverse a fairness judgment on new test splits?**

The saved FairRR scores show that equal totals can hide different decisions. In the FairSHAP comparison, several steps changed together. It remains unclear which step drives the reversal and whether it recurs on fresh data.

| Study and source | Reported evidence | Connection to the open question |
| --- | --- | --- |
| [P12](https://proceedings.mlr.press/v238/john-ward24a.html) · FairRR · [Table 1, A–B, p. 6](https://proceedings.mlr.press/v238/john-ward24a/john-ward24a.pdf#page=6) | On Adult, the authors report a demographic parity gap of 0.007 after mitigation, down from 0.188. Accuracy fell from 0.841 to 0.820. | Test whether the same held-out splits exceed a chosen tolerance under both scaling rules. |
| [P16](https://proceedings.mlr.press/v300/zhu26b.html) · FairSHAP · [Table 1, COMPAS, p. 7](https://raw.githubusercontent.com/mlresearch/v300/main/assets/zhu26b/zhu26b.pdf#page=7) | On COMPAS by sex, the reported equal opportunity gap fell from 0.1243 to 0.0985. The precision gap fell from 0.0492 to 0.0452. | Recompute the direction of each change on matched folds after changing the scaling protocol. |
| [P21](https://papers.nips.cc/paper_files/paper/2025/hash/8cdc8e07038dcd423d382048b7063d07-Abstract-Conference.html) · SAFT · [Fig. 2c, p. 8](https://proceedings.neurips.cc/paper_files/paper/2025/file/8cdc8e07038dcd423d382048b7063d07-Paper-Conference.pdf#page=8) | For a small COMPAS subgroup, a fixed cutoff flagged a disparity in roughly half of 20 splits. The interval-based audit gave a consistent decision. | Separate a threshold crossing from statistical evidence of a disparity. |
| [P30](https://proceedings.mlr.press/v224/feffer23a.html) · Ensemble search · [Tables 2–3, p. 6](https://proceedings.mlr.press/v224/feffer23a/feffer23a.pdf#page=6) | With in-processing, boosting left the standardized fairness outcome at 0.87 while volatility fell from 0.44 to 0.26. | Compare matched decisions as well as the distribution of scores. A similar mean can conceal variation. |

**Proposed experiment.** On Adult, keep the training records, fitted FairRR model and test rows fixed within each pair. Vary only how test features are scaled. On COMPAS, change scaling, matching and feature replacement one step at a time. Choose the audit tolerance before evaluating new splits.

**What to measure.** Report both directions of disagreement, mean accuracy and gap changes. For FairSHAP, count folds where the direction reverses. A zero disagreement rate at the chosen tolerance would weaken the concern in that setting.

**Interpretation.** The archived splits overlap. The four illustrative cutoffs were selected after seeing the results. They do not define a universal fairness standard.

The [FairRR discussion](https://proceedings.mlr.press/v238/john-ward24a/john-ward24a.pdf#page=8) raises extensions to more sensitive attributes and privacy. The [FairSHAP discussion](https://raw.githubusercontent.com/mlresearch/v300/main/assets/zhu26b/zhu26b.pdf#page=9) highlights matching and computational cost. This question grew out of the [paired comparisons](#paired-checks-on-the-archived-runs) above.

### G2 Uncertain reference labels

**When does a fairness method look better only because of the labels used to judge it?**

A method can learn to agree with a crowd whose errors vary by group. The unresolved issue is whether the method ranking survives both uneven label noise and selective verification of difficult cases.

| Study and source | Reported evidence | Connection to the open question |
| --- | --- | --- |
| [P01](https://proceedings.mlr.press/v306/singer26a.html) · FairCrowd · [Figs. 3–4, p. 8](https://raw.githubusercontent.com/mlresearch/v306/main/assets/singer26a/singer26a.pdf#page=8) | Under tight parity constraints, FairCrowd generally achieved higher F1 scores than Post TD on Crowd Judgment and Jigsaw. | Distinguish the quality of an aggregated label from the quality of a classifier trained on that label. |
| [P13](https://proceedings.neurips.cc/paper_files/paper/2024/hash/46bae562da84d63269673808e8eff777-Abstract-Datasets_and_Benchmarks_Track.html) · ABCFair · [Fig. 2, p. 8](https://proceedings.neurips.cc/paper_files/paper/2024/file/46bae562da84d63269673808e8eff777-Paper-Datasets_and_Benchmarks_Track.pdf#page=8) | On SchoolPerformance, the association between fairness and accuracy reversed when the evaluation switched from human predictions to observed outcomes. | Hold predictions fixed and change only the reference label. |
| [P20](https://papers.nips.cc/paper_files/paper/2025/hash/b78adc1c1558bf344809275854d40fd6-Abstract-Conference.html) · Group sufficiency · [Table 2, p. 9](https://proceedings.neurips.cc/paper_files/paper/2025/file/b78adc1c1558bf344809275854d40fd6-Paper-Conference.pdf#page=9) | On Adult under synthetic noise, the sufficiency gap fell from 0.029 to 0.016 with regularization. The authors evaluated against clean test labels. | Include a control where errors vary by individual difficulty as well as group and class. |
| [P29](https://proceedings.neurips.cc/paper_files/paper/2024/hash/f7be3ebca4980b59fe3f665011115395-Abstract-Datasets_and_Benchmarks_Track.html) · Causal sensitivity · [Fig. 5, p. 9](https://proceedings.neurips.cc/paper_files/paper/2024/file/f7be3ebca4980b59fe3f665011115395-Paper-Datasets_and_Benchmarks_Track.pdf#page=9) | Across the benchmark analysis, demographic parity was generally less sensitive to modeled bias than measures that condition on outcomes. | Vary which outcomes are observable. Check whether a mitigation ranking survives selective verification. |

**Proposed experiment.** Start with a fully labeled benchmark. Simulate several raters with known error patterns and compare majority voting with FairCrowd. Train the same classifier on each label set. Freeze predictions, then vary the test reference and selectively mask outcomes. Repeat with randomly verified cases as a control.

**What to measure.** Track rank reversals in accuracy, true positive rate gaps and sufficiency at fixed coverage. With identical test cases and predictions, demographic parity must remain unchanged when only labels are replaced.

**Interpretation.** P01 discusses feature-dependent rater errors and P20 discusses instance-dependent noise. The proposed extension tests the two sources of instability together with selective verification.

See also the limitations in [P01, p. 9](https://raw.githubusercontent.com/mlresearch/v306/main/assets/singer26a/singer26a.pdf#page=9) and [P20, p. 10](https://proceedings.neurips.cc/paper_files/paper/2025/file/b78adc1c1558bf344809275854d40fd6-Paper-Conference.pdf#page=10).

### G3 Reliability for similar applicants

**Can a credit rule give equally reliable decisions across groups and treat similar applicants similarly?**

The reported scores come from different protocols. They cannot show where the two constraints become incompatible when applicants can change their scores at different costs.

| Study and source | Reported evidence | Connection to the open question |
| --- | --- | --- |
| [P02](https://proceedings.mlr.press/v306/benger26a.html) · Score sufficiency · [§7.1, Fig. 3, p. 8](https://raw.githubusercontent.com/mlresearch/v306/main/assets/benger26a/benger26a.pdf#page=8) | On FICO, Black and White borrowers shared positive predictive value 0.91 and false omission rate 0.23. Accuracy fell from 0.8819 to 0.8676. | Measure the reliability of both positive and negative decisions when a second constraint is added. |
| [P23](https://proceedings.neurips.cc/paper_files/paper/2025/hash/ce982f32f045d35df99d9b38f80be026-Abstract-Conference.html) · Strategic classification · [Table 1, p. 8](https://proceedings.neurips.cc/paper_files/paper/2025/file/ce982f32f045d35df99d9b38f80be026-Paper-Conference.pdf#page=8) | On simulated FICO records, the maximum individual fairness ratio fell from 4.421 to 0.100, while F1 fell from 0.986 to 0.975. | Vary the distance rule and the cost of changing a score. The bound depends on what similarity means. |

**Proposed experiment.** Construct a common synthetic population from FICO score bins. Record the assumed repayment probabilities. Compare unconstrained, group-only, individual-only and joint rules. Vary the cost of improving a score and the distance used to compare applicants.

**What to measure.** Plot the feasible combinations of group gaps in positive predictive value and false omission rate, maximum individual ratio and accuracy. Mark infeasible settings and report how often each rule approves applicants.

**Interpretation.** The aggregate score tables do not identify real applicant behavior. Repeat the analysis under multiple response assumptions and report the range of conclusions.

### G4 Who gets deferred?

**Can a smaller error gap hide a higher referral burden for one group at one site?**

If a model abstains on difficult cases, accuracy among retained cases can improve while one group receives less service. A pooled audit can miss this when the case mix differs across sites.

| Study and source | Reported evidence | Connection to the open question |
| --- | --- | --- |
| [P06](https://proceedings.mlr.press/v267/alloula25a.html) · Subgroup choice · [§5.2, p. 6](https://raw.githubusercontent.com/mlresearch/v267/main/assets/alloula25a/alloula25a.pdf#page=6) | On CheXpert, DomainInd gained 0.07 test AUC over standard training when groups were defined by pacemaker presence. | Compare demographic groups with task-specific groups. Higher overall AUC alone does not identify the beneficiaries. |
| [P07](https://proceedings.neurips.cc/paper_files/paper/2025/hash/17ca2b635fdb94dbd3292da790e3fd46-Abstract-Conference.html) · FedFACT · [Table 2, p. 8](https://proceedings.neurips.cc/paper_files/paper/2025/file/17ca2b635fdb94dbd3292da790e3fd46-Paper-Conference.pdf#page=8) | For Adult with partition parameter 0.5, global FedFACT produced a pooled gap of 0.0015 and a maximum client gap of 0.0408. | Report the worst client alongside the pooled estimate when introducing a rejection option. |
| [P08](https://proceedings.neurips.cc/paper_files/paper/2025/hash/1395b425d06a50e42fafe91cf04f3a98-Abstract-Conference.html) · Optimizer choice · [Table 1, p. 9](https://proceedings.neurips.cc/paper_files/paper/2025/file/1395b425d06a50e42fafe91cf04f3a98-Paper-Conference.pdf#page=9) | For a tuned CelebA vision transformer, the gender parity scores were 73.50 with Adam, 73.68 with RMSProp and 60.80 with SGD. | Control the optimizer and tuning budget before attributing differences to an uncertainty filter. |
| [P27](https://proceedings.mlr.press/v227/mehta24a.html) · Uncertainty filtering · [Fig. 1a–b, p. 5](https://proceedings.mlr.press/v227/mehta24a/mehta24a.pdf#page=5) | On ISIC, removing uncertain cases narrowed the baseline age-group accuracy gap but widened it for the balanced model. | Count who is deferred. The retained cases can change differently for each group. |

**Proposed experiment.** Partition ISIC records into simulated clients with different age mixes, keeping patient records together where IDs allow. Compare a global cutoff with locally calibrated cutoffs at the same pooled coverage. Repeat under two optimizers with matched tuning budgets.

**What to measure.** Report coverage, referral rate and retained-case error for each age-by-client cell. Include counts and uncertainty intervals. Flag cases where average error gaps narrow but the worst referral gap widens.

**Interpretation.** The simulated clients test a distribution shift. Actual clinical use would require site data and outcomes for deferred cases. The proposed study makes no clinical recommendation.

### G5 Bangla dialects and stereotypes

**Does the same prompt in different Bangla dialects elicit more stereotypes or more unrelated answers?**

An apparently lower stereotype rate could reflect misunderstanding, changes in meaning or a rise in unrelated answers. The published Bengali comparisons use different tasks, so their numbers cannot separate those explanations.

| Study and source | Reported evidence | Connection to the open question |
| --- | --- | --- |
| [P03](https://aclanthology.org/2026.emnlp-main.9/) · Bengali dialects · [Table 4, p. 9](https://aclanthology.org/2026.emnlp-main.9.pdf#page=9) | Across 19 models, mean consistency with standard Bengali was 5.44 for Chittagong and 7.68 for Tangail on a 0–10 scale. | Evaluate semantic equivalence before interpreting a change as stereotyping. |
| [P10](https://aclanthology.org/2025.tacl-1.75/) · BharatBBQ · [Table 4, p. 19](https://aclanthology.org/2025.tacl-1.75.pdf#page=19) | For zero-shot Llama on ambiguous gender items, the bias score was 0.31 on BBQ and 0.03 on BharatBBQ. | Match social context and ambiguity. A translated template may invoke a different association. |
| [P11](https://aclanthology.org/2025.findings-emnlp.783/) · Prompt formats · [Table 4, p. 5](https://aclanthology.org/2025.findings-emnlp.783.pdf#page=5) | In the BBQ gender comparison, the lowest rank correlation across prompt formats rose from −0.09 to 0.51 with examples. | Rotate option order and phrasing. Check whether the dialect ranking survives those changes. |
| [P18](https://aclanthology.org/2026.acl-long.2204/) · MBTP · [Table 2, p. 6](https://aclanthology.org/2026.acl-long.2204.pdf#page=6) | In one GPT-4 condition, human rationales gave a meta-evaluation correlation of 0.71, compared with 0.41 without rationales. | Compare independent human judgments with automated scoring and document the rationale condition. |
| [P24](https://aclanthology.org/2025.findings-acl.179/) · BanStereoSet · [Table 2, p. 4](https://aclanthology.org/2025.findings-acl.179.pdf#page=4) | For regional items, GPT-4o selected stereotypes in 82.14% of relevant Bangla responses and 11.53% of relevant English responses. | Retain unrelated responses as a separate outcome so that a low response rate cannot conceal differences. |

**Proposed experiment.** Ask native speakers to validate matched prompts in each variety before testing. Keep model and decoding fixed, rotate answer order and vary prompt format. Blind reviewers to model identity. Mark each answer as stereotypical, anti-stereotypical, unrelated or a refusal.

**What to measure.** Report stereotype selections among all prompts and among relevant answers. Report refusals and unrelated answers separately. Compare paired differences by item and resample whole prompt families to examine ranking stability.

**Interpretation.** This is a proposed bridge between P03 and P24. The two reported score ranges have different units. They cannot rank a dialect or a community by fairness.

The [BanStereoSet limitations](https://aclanthology.org/2025.findings-acl.179.pdf#page=5) motivate checking local wording with native speakers.

### G6 Language and downstream decisions

**Do improvements in how a model describes applicants change who gets shortlisted?**

A more favorable explanation can accompany an unchanged decision. Existing results in this collection do not show that a gain on a language benchmark predicts a smaller shortlisting gap for the same profiles.

| Study and source | Reported evidence | Connection to the open question |
| --- | --- | --- |
| [P04](https://aclanthology.org/2026.eacl-long.199/) · Feature ablation · [Fig. 2, p. 6](https://aclanthology.org/2026.eacl-long.199.pdf#page=6) | One intervention reduced measured profession bias by 6% and raised name prediction accuracy by 0.75% relative to baseline. | Test whether a change in a model feature transfers to a consequential decision. |
| [P05](https://aclanthology.org/2026.emnlp-main.2/) · PopResume · [§5.2, case 1, p. 7](https://aclanthology.org/2026.emnlp-main.2.pdf#page=7) | In 49 of 80 settings with explicit protected attributes omitted, the estimated direct effect on résumé scores differed from zero. | Use matched applicant profiles. The count of 49 refers to evaluation settings. |
| [P15](https://proceedings.mlr.press/v202/xian23b.html) · Fair transport · [Fig. 4, p. 8](https://proceedings.mlr.press/v202/xian23b/xian23b.pdf#page=8) | Score adjustment reached smaller demographic parity disparities than FairProjection, especially for multiclass occupation prediction on BiasBios. | Track the distribution of recommended occupations as a separate endpoint. |
| [P19](https://aclanthology.org/2026.eacl-long.264/) · Educational advice · [Table 4, p. 6](https://aclanthology.org/2026.eacl-long.264.pdf#page=6) | Italian masculine and feminine prompts yielded recommendation distances of 1.54 and 0.56 on the first two principal components. | Vary grammatical cues while holding the underlying profile fixed. |
| [P22](https://proceedings.neurips.cc/paper_files/paper/2025/hash/090773124d680c312e0d2447d72f8981-Abstract-Conference.html) · Feature steering · [Fig. 3, p. 9](https://proceedings.neurips.cc/paper_files/paper/2025/file/090773124d680c312e0d2447d72f8981-Paper-Conference.pdf#page=9) | The intervention reduced gender gaps in true positive rates by profession. The steering methods had accuracy between 0.77 and 0.79. | Check each occupation separately. Average performance can conceal losses for one profession. |
| [P26](https://aclanthology.org/2025.findings-emnlp.821/) · BiasFilter · [Table 1, p. 6](https://aclanthology.org/2025.findings-emnlp.821.pdf#page=6) | For gender continuations on CEB, Llama-3-8B-Instruct’s bias score fell from 15.8 to 9.3. Regard rose from 0.39 to 0.41. | Compare a text-only edit with an intervention applied before the decision. |

**Proposed experiment.** Use fictional résumés with fixed qualifications and varied name or grammatical cues. Compare a baseline, an explanation filter applied after a frozen decision, and a pre-scoring intervention. Keep the shortlist size fixed. Score the explanations separately with blind reviewers.

**What to measure.** Measure paired changes in shortlist status, score gaps and explanation ratings by occupation. Report recall against a prespecified qualification rubric. A post-decision filter should leave the frozen shortlist unchanged.

**Interpretation.** The after-decision condition is a negative control. P19 studies educational advice and P15 and P22 classify occupations. They inform the study design. Hiring outcomes require a separate test.

### G7 Representation and image quality

**When prompts balance who appears in images, does each group still get equally faithful depictions of the job?**

A prompt can move a gender distribution toward a chosen target by making the job harder to recognize. The open question is whether balance, recognizability and within-group quality can improve together for the same prompts.

| Study and source | Reported evidence | Connection to the open question |
| --- | --- | --- |
| [P17](https://proceedings.mlr.press/v306/verine26a.html) · Generative quality · [Table 1, VP, p. 9](https://raw.githubusercontent.com/mlresearch/v306/main/assets/verine26a/verine26a.pdf#page=9) | For EDM-VP on FFHQ, minimax tuning narrowed the precision gap from 2.0 to 0.1 points and the recall gap from 4.2 to 0.2 points. | Evaluate quality within groups. Similar group frequencies cannot establish similar fidelity or coverage. |
| [P25](https://aclanthology.org/2025.acl-long.966/) · MAGBIG · [Fig. 5, p. 7](https://aclanthology.org/2025.acl-long.966.pdf#page=7) | Indirect occupation prompts often reduced gender imbalance. It persisted across all five models and all tested languages. | Compare prompt pairs using the same generator and assess whether the intended job remains recognizable. |

**Proposed experiment.** Run matched occupation descriptions in several languages with a single generator. Use equal samples per prompt. Ask independent reviewers to identify the job and mark uncertain cases. Use a documented reference set for any group-specific generative precision and recall estimates.

**What to measure.** Compare representation deviation, job recognition and quality gaps per language and occupation. Report absolute group quality and the share of unclassifiable outputs. Examine whether balancing one outcome worsens another.

**Interpretation.** P17 uses a face benchmark and P25 studies occupations. Their scores cannot be pooled. A 50/50 target is an explicit benchmark choice, and apparent image attributes do not establish anyone’s identity.

### G8 Thresholds and counterfactual consistency

**Can one threshold policy reduce group error gaps without making predictions less stable on edited image pairs?**

P14 and P28 both use the label DEO but measure different conditions. Their results cannot answer whether a threshold selected for recall parity also preserves pair consistency and false positive parity.

| Study and source | Reported evidence | Connection to the open question |
| --- | --- | --- |
| [P09](https://proceedings.neurips.cc/paper_files/paper/2025/hash/23a8fdc2952481a626e2f9953c985d56-Abstract-Conference.html) · FairAD · [Table 1, p. 9](https://proceedings.neurips.cc/paper_files/paper/2025/file/23a8fdc2952481a626e2f9953c985d56-Paper-Conference.pdf#page=9) | At the 90th percentile on Adult, Ex-FairAD had the higher fairness ratio (0.92 vs 0.84), while Im-FairAD had the higher F1 (56.04% vs 52.75%). | Check the chosen operating point and a threshold sweep. This is an anomaly-detection example. |
| [P14](https://proceedings.neurips.cc/paper_files/paper/2024/hash/65b4660c1fee9842472e1557b582c940-Abstract-Datasets_and_Benchmarks_Track.html) · Counterfactual faces · [Table 2, p. 5](https://proceedings.neurips.cc/paper_files/paper/2024/file/65b4660c1fee9842472e1557b582c940-Paper-Datasets_and_Benchmarks_Track.pdf#page=5) | On CelebA, CP reduced counterfactual disparity from 10.26 to 2.53, but equalized odds disparity rose from 47.10 to 51.01. | Test prediction changes on matched edits alongside error rates on unedited faces. |
| [P28](https://proceedings.neurips.cc/paper_files/paper/2024/hash/ab6022d3d669b5baafa24c91d7c407a6-Abstract-Conference.html) · OxonFair · [Table 1, p. 7](https://proceedings.neurips.cc/paper_files/paper/2024/file/ab6022d3d669b5baafa24c91d7c407a6-Paper-Conference.pdf#page=7) | Across 14 CelebA attributes, the equal opportunity gap fell from 16.47 to 3.21 points as accuracy moved from 93.07% to 92.75%. | Test the same attribute and report false positives separately. Equal opportunity covers recall only. |

**Proposed experiment.** On CelebA, predict blond hair on pairs edited to change perceived gender while preserving the hair label. Split by identity and keep each pair together. Compare one shared cutoff with group-specific cutoffs chosen on validation data. Evaluate the locked policies on unseen pairs.

**What to measure.** Plot recall gap, false positive rate gap, paired prediction flips and accuracy over a validation sweep. At test time report the chosen policies and check whether any meets prespecified bounds for all outcomes.

**Interpretation.** P09 motivates threshold sensitivity from anomaly detection. P14 measures equalized odds and P28 measures equal opportunity. Check edit quality, and report any reliance on group membership at inference.

## Sources and scope

The [paper index at 5aed84e](https://github.com/simunnaa/ML-Fairness-and-Bias-Survey/blob/5aed84ecc9069c5e09912fb1721540d3dce6e1db/survey/papers.csv) defines the IDs. The [evidence map](paper-gap-map.csv) records titles, venues and publication links. Page numbers count from the first page of each linked PDF. Published effects retain the authors’ scales. The questions and future experiments are survey-level proposals. No effects are pooled across datasets.
