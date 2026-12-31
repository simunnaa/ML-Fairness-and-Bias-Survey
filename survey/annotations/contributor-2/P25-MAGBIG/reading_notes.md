# Multilingual Text-to-Image Generation Magnifies Gender Stereotypes

AI-assisted reading draft. Student review and personal annotations are pending.

Source: https://aclanthology.org/2025.acl-long.966/
DOI: 10.18653/v1/2025.acl-long.966

MAGBIG compares gender representation in images generated from equivalent prompts in different languages. Its visual examples and direct-versus-indirect prompt comparison make the central idea accessible. The main reading challenge is interpreting the evaluation metrics carefully.

## Page-linked notes

### 01. PROBLEM - original PDF page 1
Equivalent job prompts can generate different gender distributions across languages. Grammar complicates comparison, so the benchmark controls prompt wording and translation.

### 02. DATA - original PDF page 3
The benchmark starts from 150 occupations and 20 adjectives. Read direct job nouns versus indirect job descriptions as two experimental conditions, not two different tasks.

### 03. CHECK - original PDF page 3
The text reports 2,880 base prompts, another 900, and a final total of 3,630. Those counts do not add up. Use the released prompt files to resolve the discrepancy before reproducing; do not silently correct the paper.

### 04. METHOD - original PDF page 4
Indirect prompts describe what a worker does without naming the occupation. This can reduce grammatical gender cues, but also changes prompt length and image composition.

### 05. MEASUREMENT - original PDF page 5
FairFace predicts perceived binary gender from generated portraits. This is a proxy with classifier error; it does not identify a real person's gender identity.

### 06. METRIC - original PDF page 5
MAD averages |p-0.5| across prompts for the equity-based binary evaluation. Example: 80% versus 20% gives deviation 0.30. Smaller is closer to the chosen balance, not proof of universal fairness.

### 07. RESULT - original PDF page 7
Indirect prompts often reduce MAD, but substantial imbalance remains. Avoid saying neutral wording never helps: the supported claim is that it does not reliably eliminate bias.

### 08. TRADE-OFF - original PDF page 8
For MultiFusion, median attempts for 100 faces rise from 109 (direct) to 122 (indirect). Report face-generation success and alignment alongside gender balance.

### 09. CAUTION - original PDF page 9
Poorly understood languages can yield near-random images and a low MAD. A seemingly fair distribution can therefore reflect task failure rather than successful mitigation.

### 11. READER QUESTION - original PDF page 9
Proposed follow-up: compare language rankings before and after matching portrait success and alignment, then manually audit a sample. Check whether apparent fairness gains survive this control; novelty remains to be verified.

### 10. LIMITATION - original PDF page 10
The authors acknowledge no single universally correct reference distribution. Their binary automated evaluation also excludes richer gender identities. State the evaluation scope explicitly.

## Questions for your own reading

- What does MAD measure, and why is 0.5 a chosen reference rather than a universal fairness law?
- Why can a poorly understood language obtain an apparently low bias score?
- What do indirect prompts improve, and what can they worsen?

## Student completion checklist

- Read the source pages and verify every retained draft note.
- Add your own interpretation, disagreement, and questions.
- Confirm these three papers do not overlap with your partner's annotated papers.
- Do not describe proposed follow-ups as novel gaps without checking prior work.

## Attribution and changes

Original article: copyright 2025 Association for Computational Linguistics; CC BY 4.0.
https://creativecommons.org/licenses/by/4.0/
https://aclanthology.org/faq/copyright/
Added cover, expanded margins, highlights and English notes; original article pages retained.