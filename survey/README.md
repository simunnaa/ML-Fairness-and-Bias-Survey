# Literature survey

The [paper index](papers.csv) uses a stable ID for each paper so that sources can be matched across the taxonomy, comparisons and experiments.

## Selection criteria

The survey covers 25–30 relevant studies from 2023–2026, prioritizing recent peer-reviewed work from 2025–2026. The selection allows up to three existing surveys and a maximum of 20% arXiv preprints. Each entry requires a DOI or working link.

## Comparison criteria

The taxonomy groups all selected papers by their research focus. The comparison covers datasets, methods, evaluation metrics and reported results. Fairness comparisons specify the positive outcome, the groups under comparison, the metric definition and whether higher or lower values indicate greater fairness.

## Research gaps and future directions

[Taxonomy](taxonomy/README.md) · [Comparative analysis](comparative-analysis/README.md) · [Datasets and evaluation](datasets-and-evaluation/README.md) · [Research gaps](research-gaps/README.md)

These eight questions synthesize the 30 selected studies. Each paper has one primary entry for traceability. The questions describe what the cited evidence leaves unresolved in a defined setting. They do not establish priority across the entire literature.

| Unsolved question | Supporting paper IDs | Evidence or limitation | Possible next experiment |
| --- | --- | --- | --- |
| [G1 · Stability across data splits](research-gaps/README.md#g1-stability-across-data-splits) — How often will changing the scaling rule reverse a fairness judgment on new test splits? | P12, P16, P21, P30 | On Adult, both scaling rules flagged 57 of 100 FairRR splits at a 0.005 limit, yet disagreed on 10 splits. | Repeat the paired comparison on new splits with a tolerance chosen in advance. |
| [G2 · Uncertain reference labels](research-gaps/README.md#g2-uncertain-reference-labels) — When does a fairness method look better only because of the labels used to judge it? | P01, P13, P20, P29 | Voting rules change consensus labels. Changing the evaluation label can reverse an apparent accuracy trade-off. | Score the same predictions against recorded outcomes, noisy votes and independently checked labels. |
| [G3 · Reliability for similar applicants](research-gaps/README.md#g3-reliability-for-similar-applicants) — Can a credit rule give equally reliable decisions across groups and treat similar applicants similarly? | P02, P23 | FICO studies measure group reliability and individual differences under different data constructions. | Use one simulated applicant pool and vary the individual bound under a fixed group reliability tolerance. |
| [G4 · Who gets deferred?](research-gaps/README.md#g4-who-gets-deferred) — Can a smaller error gap hide a higher referral burden for one group at one site? | P06, P07, P08, P27 | Aggregate performance can hide a large local disparity. Filtering changes which people remain in the test set. | Compare global and local uncertainty cutoffs at the same overall coverage and report referrals per group. |
| [G5 · Bangla dialects and stereotypes](research-gaps/README.md#g5-bangla-dialects-and-stereotypes) — Does the same prompt in different Bangla dialects elicit more stereotypes or more unrelated answers? | P03, P10, P11, P18, P24 | Dialect consistency and stereotype selection use different reference answers and denominators. | Compare matched regional items in standard Bangla, Chittagong and Tangail using two denominators. |
| [G6 · Language and downstream decisions](research-gaps/README.md#g6-language-and-downstream-decisions) — Do improvements in how a model describes applicants change who gets shortlisted? | P04, P05, P15, P19, P22, P26 | Associations, text quality, occupation recognition and résumé judgments are distinct outcomes. | Use matched synthetic profiles and compare a text-only edit with an intervention before scoring. |
| [G7 · Representation and image quality](research-gaps/README.md#g7-representation-and-image-quality) — When prompts balance who appears in images, does each group still get equally faithful depictions of the job? | P17, P25 | Prompt changes affect representation. Image fidelity and diversity can change independently of group frequency. | Pair explicit and indirect job prompts while holding language, model and random seed fixed within each pair. |
| [G8 · Thresholds and counterfactual consistency](research-gaps/README.md#g8-thresholds-and-counterfactual-consistency) — Can one threshold policy reduce group error gaps without making predictions less stable on edited image pairs? | P09, P14, P28 | Edited-pair consistency, recall gaps and false positive gaps can move in different directions. | Choose cutoffs on validation data, then audit one common face attribute on original and edited test pairs. |

[Paired checks on the archived runs](research-gaps/README.md#paired-checks-on-the-archived-runs) · [Full report](research-gaps/research-gaps.pdf) · [Evidence by paper](research-gaps/paper-gap-map.csv)
