# Comparator sensitivity in matched disproportionality analysis

Reproducible code and results for the study drafted in `MANUSCRIPT.md`.

**Finding.** The indication-matched active comparator is the standard remedy for
confounding by indication in spontaneous-report signal detection. Enumerated
across **44 signals and 580 analyses**, comparator choice alone moves the point
estimate by a median factor of **1.97** (max 11.0) and reverses the verdict in
**15 of 44** signals (34%). Reversal is governed entirely by effect size:

| geometric-mean matched ROR | signals | reversed |
|---|---|---|
| ≥ 2.0 | 22 | **0 (0%)** |
| < 2.0 | 22 | **15 (68%)** |

Precision plays no part — the correlation between log report count and log
fold-range is **−0.13**. In **43 of 44** signals the comparator-induced range
exceeds the published confidence interval.

Every number comes from the public openFDA endpoint
(`https://api.fda.gov/drug/event.json`, 21,054,159 FAERS reports). No key, no
private data, no institutional access. Re-running reproduces the paper.

![Figure 2](figure2.svg)

## Headline results

Quetiapine → somnolence reverses on 7,470 reports; lithium → nephrogenic
diabetes insipidus is unanimous at ROR ≈ 190 on 468. More data does not fix
this — it is a specification problem, not a sampling one.

Semaglutide → suicidality is the clearest reversal: 15 defensible comparator
sets from the same indication give RORs from **0.59 to 3.10**, eight null and
seven signalling, on a question the EMA PRAC has reviewed and closed.

Three established effects signal in **no** comparator subset at all — clozapine
→ seizure, mirtazapine → weight gain, fluoxetine → sexual dysfunction — because
the comparators share the adverse effect. Matching blinds the method to class
effects.

![Figure 1](figure1.svg)

## Files

| file | what it does |
|---|---|
| `pvsignal.py` | engine — ROR, PRR, IC/BCPNN, Norén Ω, comparator machinery |
| `validate.py` | control suite — known pharmacology must be recovered first |
| `audit.py` | five nested analyses per signal, crude → strictest |
| `surface.py` | enumerates every comparator subset (the core experiment) |
| `panel.py` | the 44-signal panel with ground-truth labels and comparator pools |
| `panel_surface.py` | resumable run over the full panel |
| `analyze.py` | primary, stratified and threshold analyses |
| `figure.py` | generates `figure1.svg` |
| `MANUSCRIPT.md` | the paper |
| `*.json` | full result sets |

## Reproducing

```bash
python3 validate.py    # control suite: 8/8 and 7/7 sensitivity, 0 false alarms
python3 audit.py       # nested-analysis audit
python3 panel.py          # verify MedDRA terms and case counts
python3 panel_surface.py  # 580 analyses across 44 signals (resumable)
python3 analyze.py        # all reported statistics
python3 figure.py         # figure1.svg, figure2.svg
```

Responses are cached in `.cache/`, so re-runs cost nothing. Requires Python
3.10+ and `scipy`. Set `OPENFDA_KEY` to raise the 1000-request daily ceiling.

## Two traps this code documents

**MedDRA preferred terms must be verified, not guessed.** `"lithium toxicity"`
is not a preferred term; FAERS codes the event under `TOXICITY TO VARIOUS
AGENTS`. Querying the plausible term returns zero reports and looks exactly
like a true negative. Check every term against
`count=patient.reaction.reactionmeddrapt.exact` first.

**Ω masks interactions when one drug dominates.** Norén's null is "the pair is
no riskier than the riskier drug alone", so a real interaction stays silent when
one component already carries a high reporting rate for the event — see section
E of `validate.py` output. Report the pair ROR alongside Ω.

## Interpretation limits

Disproportionality measures describe reporting patterns, not incidence and not
causation. Confounding by indication, notoriety bias and differential
ascertainment are not removable by any statistic here. These analyses are
hypothesis-generating; write-ups should follow READUS-PV.

## Citation

Tarhouni N. *Below a reporting odds ratio of 2, matched disproportionality verdicts are decided by comparator choice: an analysis of 44 signals in the FDA Adverse Event Reporting System.* 2026. Code, data and manuscript archived on Zenodo:
https://doi.org/10.5281/zenodo.25190351


Analysis design, code and drafting were carried out with AI assistance
(Claude Opus 5 and Claude Opus 5.5, Anthropic). The author specified the
research question, selected the anchor signals and comparator pools, verified
the results, and is responsible for all content.

## Offline reproduction

Every openFDA response used in this study is archived in `cache.tar.gz`
(1,357 responses). Unpack it first and the scripts reproduce every published
number with no network access:

```bash
./restore_cache.sh
python3 analyze.py
python3 figure.py
```

## Licence

Code: MIT. Manuscript and figures: CC BY 4.0. See `LICENSE`.
