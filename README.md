# What is MANTA's animal welfare result measuring?

A desk analysis of whether the model ordering in MANTA ([Luong et al.,
arXiv:2605.16301](https://arxiv.org/abs/2605.16301)) is distinguishable from
published sycophancy and general capability orderings, plus the two experiments
I plan to run next.

**Read it here: [FILL, your GitHub Pages URL]**

## Summary

MANTA scores frontier models on whether they hold an animal welfare position
across three turns of scripted adversarial pushback. Claude Opus 4.7 leads at
mean AWVS 0.760, Gemini 3.1 Flash Lite comes last at 0.309, and that ordering is
being read as evidence for character-based alignment producing better welfare
outcomes.

Across the models I could match, MANTA's ordering correlates moderately with
general capability (Spearman +0.64, n=7) and not at all with the nearest public
sycophancy leaderboard (-0.10 conditional, n=5). The sycophancy null turns out to
be mechanical: that benchmark's least sycophantic models earn their scores by
declining to commit, which is exactly what MANTA's rubric penalises.

Searching for a better comparison surfaced two further explanations for the
result that I haven't seen raised, both concerning how the benchmark was built
rather than what the models value. Details in the writeup.

Nothing here reaches conventional significance. Five to seven overlapping models
is not enough orderings for that. Signs and rough magnitudes are the defensible
claims.

## Contents

| File | What it is |
|---|---|
| `index.html` | The full analysis. Self-contained, figures and code embedded. |
| `manta-analysis-code.py` | Rank correlations, exact permutation tests, power calculation. |
| `manta-figures-code.py` | Generates both figures. |
| `requirements.txt` | numpy, scipy, matplotlib. |

## Running it

```
pip install -r requirements.txt
python manta-analysis-code.py
python manta-figures-code.py
```

Both scripts are self-contained. The published tables they use are transcribed as
literals at the top of each file, with the source and snapshot date noted in
comments, so nothing is fetched at runtime.

## Sources

All numbers come from published tables, cited in the writeup and transcribed in
the code:

- MANTA, arXiv:2605.16301, Table 4 and Appendices F and G
- [lechmazur/sycophancy](https://github.com/lechmazur/sycophancy), snapshot of 20 May 2026
- Artificial Analysis Intelligence Index, mirrored by BenchLM, 31 July 2026
- SYCON-Bench, [arXiv:2505.23840](https://arxiv.org/abs/2505.23840)
- LURE, [arXiv:2605.26438](https://arxiv.org/abs/2605.26438), Section 6 and Appendix D

## Corrections

Matching models across three sources is the step most likely to be wrong, since
MANTA does not always state model variants or reasoning settings and the other
sources use different names for what may be the same model. Corrections are
welcome, by issue or by email at [FILL].

Revisions are tracked in this repository's commit history. Substantive changes to
any claim will be noted at the top of the writeup rather than made silently.
