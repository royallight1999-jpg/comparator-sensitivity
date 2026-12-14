---
title: "Below a reporting odds ratio of 2, matched disproportionality verdicts are decided by comparator choice"
author: "Najieb Tarhouni"
date: "5 December 2026"
geometry: a4paper, margin=2.4cm
fontsize: 11pt
linestretch: 1.15
colorlinks: true
header-includes:
  - \usepackage{float}
  - \floatplacement{figure}{H}
  - \usepackage{caption}
  - \captionsetup[figure]{font=small,labelformat=empty,justification=raggedright,singlelinecheck=false}
---

\begin{center}
Independent researcher\\
ORCID: 0009-0006-0682-8011\\
Correspondence: najiebtarhouni@gmail.com
\end{center}

\vspace{4mm}

# Abstract

**Background.** Crude disproportionality analyses of spontaneous-report
databases are confounded by indication. The standard remedy is an
indication-matched active comparator. The comparator set is chosen by the
analyst and reported as a single specification, with no assessment of how much
the verdict depends on it.

**Objective.** To measure how much of a matched verdict is determined by
comparator-set choice rather than by data.

**Methods.** Forty-four drug--event signals across psychiatry, neurology,
dermatology, endocrinology and infectious disease were assembled from the FDA
Adverse Event Reporting System via openFDA (21,054,159 reports), each with a
clinically defensible comparator pool from the same indication. Every non-empty
subset of each pool was used as the comparator set, giving 580 matched
analyses. Reporting odds ratios (RORs) were computed within each matched
reference set, restricted to health-professional reports; a signal was declared
when the lower 95% confidence limit exceeded 1 with at least three cases.
Signals were labelled by external evidence as causal (n = 31), non-causal
(n = 6) or contested (n = 7); the primary outcome is computed without reference
to those labels.

**Results.** Comparator choice moved the point estimate by a median factor of
1.97 (IQR 1.51--3.30, maximum 11.00). The verdict reversed on comparator choice
alone in 15 of 44 signals (34%). Reversal was governed by effect size: of 22
signals with a geometric-mean matched ROR at or above 2.0, none reversed; of 22
below 2.0, 15 reversed (68%). Separation at that cut was perfect in one
direction. The threshold follows from the typical fold-range, since a surface
clears ROR = 1 only when its geometric mean exceeds the square root of its
fold-range. Reversal was unrelated to precision: the correlation between log
report count and log fold-range was --0.13, and a signal contributing 7,470
reports reversed while one contributing 468 did not. In 43 of 44 signals the
comparator-induced range exceeded the published confidence interval. Three
established pharmacological effects were undetectable against within-class
comparators in every subset.

**Conclusions.** Matched-comparator disproportionality is informative above a
matched ROR of about 2 and indeterminate below it, where the verdict is a
property of the analyst's comparator selection rather than of the data. We
recommend reporting the comparator sensitivity surface, and treating the
surface rather than a single estimate as the unit of evidence.

\newpage

## 1. Background

Spontaneous-report databases are the main instrument of post-marketing signal
detection, and disproportionality measures — the reporting odds ratio (ROR),
proportional reporting ratio, and Bayesian information component — are their
standard summary. These compare the share of reports for a drug that mention an
event against the same share among all other drugs in the database. That
reference set mixes every indication and every treated population, so the
comparison is confounded by indication whenever the treated disease carries its
own risk of the event. For psychiatric outcomes the confounding is severe:
patients prescribed smoking-cessation agents, weight-loss agents or
isotretinoin differ from the database average in baseline psychiatric morbidity
for reasons unrelated to the drug.

The recommended correction replaces the reference set with an
indication-matched active comparator. The correction is well motivated and
increasingly expected, and introduces a parameter. Which drugs constitute "the
same indication" is a clinical judgement with a defensible range, and each
choice yields a different reference population. Published studies resolve this
by fixing one comparator set and reporting the resulting estimate with a
confidence interval that describes sampling variability *within* that
specification and is silent about the specification itself.

The size of that silence has not, to our knowledge, been measured. We measure it
by enumeration: for each signal, running every defensible comparator subset and
recording the verdict each produces.

## 2. Methods

### 2.1 Data

All counts came from the openFDA drug-event endpoint
(`https://api.fda.gov/drug/event.json`), indexing 21,054,159 FAERS reports at
analysis. Counts were read from `meta.results.total`, so every figure here is
re-derivable from a public endpoint without privileged access.

Drugs were matched across three normalised fields
(`patient.drug.openfda.generic_name`,
`patient.drug.activesubstance.activesubstancename`,
`patient.drug.openfda.substance_name`); events on MedDRA preferred terms
(`patient.reaction.reactionmeddrapt`).

Preferred terms were verified against the index before use. This is not a
formality: `lithium toxicity` is not a MedDRA preferred term, and a query for
it returns zero reports while FAERS codes the clinical event under `TOXICITY TO
VARIOUS AGENTS` and `THERAPEUTIC AGENT TOXICITY`. A plausible term that does
not exist returns a null indistinguishable from a true negative. All 44 signals
were confirmed to carry at least 172 health-professional reports before
analysis.

### 2.2 Analysis restriction

Consumer reports constitute 9,675,768 of 21,054,159 reports (46.0%) and are the
channel through which media attention most directly enters the database. All
matched analyses were restricted to physician, pharmacist and other
health-professional reports (`primarysource.qualification` 1–3). The
restriction is applied uniformly and is not the quantity under study.

### 2.3 Measures

For a 2×2 table of reports with and without the index drug, and with and
without the event, ROR = (a·d)/(b·c) with a 95% confidence interval from the
log-scale standard error. A signal was declared when the lower limit exceeded 1
with at least three cases, matching current practice. The information component
log2((a+0.5)/(E+0.5)) with its 2.5th percentile credible limit agreed with the
ROR criterion throughout.

### 2.4 Panel and ground-truth labels

Forty-four signals were drawn from antipsychotics, antidepressants, mood
stabilisers and anticonvulsants, and from drug classes carrying prominent
psychiatric controversies. Labels reflect the strongest available external
evidence, never disproportionality.

*Causal* (n = 31): labelled warnings, mandated monitoring, or randomised
evidence of harm — clozapine and agranulocytosis, myocarditis, seizure and
ileus; olanzapine and weight gain and diabetes; risperidone and
hyperprolactinaemia and gynaecomastia; ziprasidone and citalopram and QT
prolongation; aripiprazole and impulse-control disorders; haloperidol and
tardive dyskinesia and neuroleptic malignant syndrome; lamotrigine and
Stevens–Johnson syndrome; valproate and pancreatitis and hepatic failure;
carbamazepine and agranulocytosis; lithium and nephrogenic diabetes insipidus
and hypothyroidism; and others.

*Non-causal* (n = 6): arose in spontaneous reports and was subsequently not
supported by stronger evidence. **Varenicline and neuropsychiatric events**: a
boxed warning was imposed in 2009 on post-marketing reports, with no
corresponding signal in the trial programme; the EAGLES randomised trial (8,144
smokers randomised to varenicline, nicotine patch, bupropion or placebo) found
the risk lower than suspected and the warning was removed in December 2016.
**GLP-1 receptor agonists and suicidality**: a 2023 concern from spontaneous
reports was reviewed by the EMA Pharmacovigilance Risk Assessment Committee,
which concluded in April 2024 that the evidence does not support a causal
association; a nationwide case-time-control study found no increase after
adjustment and a cohort study reported a *lower* rate of first-time suicidal
ideation with semaglutide. **Isotretinoin and psychiatric outcomes**: the
largest cohort study, covering more than 400,000 patients representing
virtually all isotretinoin courses dispensed in France from 2009 to 2016, found
no increased risk of suicide attempt, and a meta-analysis of 24 reports
(1,625,891 participants) found rates no higher than in the general population.

*Contested* (n = 7): regulatory action taken but causality disputed —
montelukast, finasteride, oseltamivir, atomoxetine, duloxetine.

### 2.5 Subset enumeration

Comparator pools of two to four drugs from the same indication were specified
per signal (for example nicotine replacement and bupropion for varenicline;
metformin, empagliflozin, sitagliptin and insulin glargine for semaglutide;
doxycycline, minocycline and lymecycline for isotretinoin; other
second-generation antipsychotics for clozapine). Every non-empty subset was
then used as the comparator set, giving 3 to 15 analyses per signal and 580 in
total. Each is exactly what a conventional study would report had its authors
chosen that subset. Within a signal the index drug's own margins are invariant,
since the index drug is always in the reference set, so only comparator margins
were refetched.

### 2.6 Outcome measures

Per signal: the proportion of subsets yielding a signal; the ratio of largest to
smallest ROR (the *comparator fold-range*); the geometric mean of the extreme
RORs; and the ratio of the fold-range to the confidence-interval fold-width of
the full-pool analysis — the factor by which a conventional report understates
uncertainty. A signal was called *unstable* when subsets disagreed.

### 2.7 Reproducibility

Code, cached results and a control suite are at https://github.com/royallight1999-jpg/comparator-sensitivity. Responses are
cached, so a re-run reproduces every figure without further API traffic. The
full panel required 208 new API calls on top of the cache. No key is needed.

## 3. Results

### 3.1 Control suite

Before any comparator analysis the engine was required to recover known
pharmacology and stay silent on baseless pairs. All eight single-drug positive
controls were detected (clozapine and agranulocytosis, ROR 22.95, 95% CI
21.97–23.97; lithium and nephrogenic diabetes insipidus, ROR 376.10,
334.99–422.24) with no false alarms in two negative controls. All seven
interaction positive controls were detected with the Norén shrinkage measure
(linezolid with sertraline and serotonin syndrome, Ω025 = 2.76) and the
negative control stayed silent.

### 3.2 Comparator choice moves the estimate by a median factor of 1.97

Across 44 signals the ratio of largest to smallest matched ROR had a median of
1.97 (IQR 1.51–3.30), ranging from 1.07 to 11.00. The extreme case, lamotrigine
and Stevens–Johnson syndrome, moved from 1.47 to 16.15 across comparator
subsets — an elevenfold swing — yet signalled in all 15, because the effect is
large enough that even that much specification uncertainty never reaches the
decision boundary. Specification uncertainty matters only relative to the
effect it is measuring.

### 3.3 One verdict in three reverses on comparator choice alone

Fifteen of 44 signals (34%) produced both signal and null verdicts across
defensible comparator subsets (Figure 1). Reversal occurred in every
ground-truth stratum: 11 of 31 causal (35%), 3 of 6 non-causal (50%), 1 of 7
contested (14%). Median fold-range was highest in the non-causal stratum (4.53
versus 1.91 causal), so the signals already known to be artefacts are also the
most comparator-sensitive.

Semaglutide and suicidality is the clearest case: 15 comparator sets drawn from
the same indication give RORs from 0.59 to 3.10, eight null and seven
signalling, on a question a regulator has reviewed and closed. An analyst
seeking a publishable signal and one seeking reassurance can each find support
in the same database on the same day, neither misreporting their own
specification.

Reversal is not confined to artefacts. Haloperidol and tardive dyskinesia
(0.70–1.95), olanzapine and weight gain (1.01–1.36), quetiapine and somnolence
(0.96–1.47) and levetiracetam and aggression (0.84–1.42) are all established
pharmacology and all reverse. Against aripiprazole alone, haloperidol appears
*protective* against tardive dyskinesia (ROR 0.70, 95% CI 0.62-0.78).

### 3.4 Stability is governed by effect size, and not at all by precision

**Table 1. Reversal by effect size.**

| geometric-mean matched ROR | signals | reversed |
|---|---|---|
| $\geq$ 2.0 | 22 | **0 (0%)** |
| < 2.0 | 22 | **15 (68%)** |

Separation at the cut is perfect in one direction: no signal above a
geometric-mean matched ROR of 2.0 reversed. Seven signals below the cut were
nonetheless stable - five stably null, and two stably positive (venlafaxine
and hypertension, ROR 1.43-1.79; citalopram and QT prolongation, 1.09-2.11),
both with unusually narrow fold-ranges of 1.26 and 1.94.

Those two cases point to why a threshold exists in this region rather than
elsewhere. A surface lies wholly above ROR = 1 when its lower extreme does,
and since the geometric mean and fold-range determine the extremes, that
requires the geometric mean to exceed the square root of the signal's own
fold-range. With a median fold-range of 1.97 and a third quartile of 3.30,
the square root runs from about 1.4 to 1.8, so a geometric mean near 2 is
where nearly every surface clears the boundary. Applied signal by signal the
rule agrees with the observed verdict in 41 of 44 cases (93%), with all three
disagreements within 0.1 of the boundary, where the sampling interval rather
than the point estimate decides. The threshold is thus a consequence of the
typical size of comparator-induced uncertainty, not a free-standing empirical
constant - which also means it will move if comparator pools are drawn more
widely than ours.

Precision plays no role (Figure 2b). The correlation between log report count
and log fold-range was −0.13. Quetiapine and somnolence reversed on 7,470
reports; lithium and nephrogenic diabetes insipidus was unanimous at ROR $\approx$ 190
on 468. Comparator sensitivity is a property of the specification, not the
sample, and does not diminish as a database grows.

### 3.5 Published intervals understate uncertainty in 43 of 44 signals

The comparator-induced range exceeded the published confidence-interval width
in 43 of 44 signals, by a median factor of 1.6 and up to 9.7. A conventional
matched analysis publishes an interval spanning a median factor of 1.17 while
an unreported choice moves the point estimate by a median factor of 1.97. The
interval is not wrong; it answers a narrower question than readers take it to
answer.

### 3.6 Matched comparators blind the method to class effects

Three established effects signalled in **no** comparator subset: clozapine and
seizure (15 subsets, ROR 0.65–0.92), mirtazapine and weight gain (0.73–0.94)
and fluoxetine and sexual dysfunction (0.65–1.06). In each case the comparators
share the adverse effect, so a perfectly matched reference set is the worst
possible choice for detecting it. This is structural, not an execution defect,
and it is invisible to anyone reading a single matched estimate.

### 3.7 Two signals worth noting on their own

Montelukast, whose 2020 boxed warning remains disputed, was the most stable
contested signal in the panel: suicidality 15/15 subsets, ROR 3.34–3.92
(fold-range 1.17); neuropsychiatric events 15/15, 2.25–2.77. Whatever its
causal status, this signal is not an artefact of comparator selection.

Oseltamivir and neuropsychiatric events, the subject of a prolonged
international controversy, signalled in none of seven subsets (ROR 0.23–1.56).
Semaglutide and liraglutide likewise showed no excess at any analysis level.
The GLP-1 concern originated in roughly 150 individual case narratives; the
database invoked never contained the signal in aggregate form.

## 4. Discussion

Indication matching addresses a real bias and should not be abandoned: it
corrected an implausible crude estimate for haloperidol and tardive dyskinesia
from 11.50 to a clinically sensible 1.45 against second-generation comparators.
The finding here is narrower and more practical. The correction is reliable
above a matched ROR of about 2 and arbitrary below it, and most published
psychiatric signals fall below that threshold.

Three failure modes appear in the panel, none remedied by a larger database.

**Verdict reversal.** A third of signals admit both verdicts within the
defensible comparator space. Which one reaches print is determined by an
unreported analyst choice.

**Notoriety bias survives matching.** Isotretinoin and psychiatric outcomes
persisted under every subset despite cohort evidence of no increased risk.
Isotretinoin is dispensed in the United States under a risk-management
programme with psychiatric monitoring its comparators do not carry, so the
differential ascertainment producing the signal is attached to the index drug
by regulation. Matching on indication does not match on surveillance intensity.

**Class effects are masked.** Section 3.6 gives three established effects that
no comparator subset detects.

Together these argue for a change in what is reported rather than in what is
computed. A matched analysis should present the distribution of estimates over
the defensible comparator space — the sensitivity surface — and the fraction of
that space yielding a signal. Enumeration is cheap: all 580 analyses required
208 API calls beyond cache and run in minutes on a mobile device. Where the
surface is unanimous, as for clozapine and myocarditis or montelukast and
suicidality, the conclusion is robust and may be stated plainly. Where it
splits, as for semaglutide and suicidality, the honest report is that the data
do not decide — more informative than either single estimate an author might
otherwise publish.

A practical rule follows from Table 1. A matched ROR below 2 should be reported
with its comparator surface or not reported as a verdict at all.

## 5. Limitations

Disproportionality measures describe reporting patterns. They are not
incidence, they do not establish causation, and no statistic here removes
confounding by indication, notoriety bias or differential ascertainment. These
analyses are hypothesis-generating.

Ground-truth labels rest on external evidence that is itself imperfect.
"Non-causal" means the best available studies found no increased risk, which is
not proof of a null effect; the isotretinoin, GLP-1 and montelukast literatures
remain active. Misclassification would alter a label's interpretation but not
the primary outcome, which is computed without reference to labels.

Comparator pools reflect our clinical judgement. A different defensible pool
yields a different surface — the paper's point rather than an escape from it;
pools are reported explicitly so others may substitute their own. Pools of two
to four drugs give 3 to 15 subsets; larger pools would widen the measured
fold-range, so the estimates here are conservative.

The ROR = 2 threshold is empirical, derived from this panel, and its exact
location should not be over-read; what the data support is that stability is
governed by effect size and that a boundary exists in this region.

FAERS contains duplicate reports; openFDA applies partial deduplication, and
residual duplication inflates counts non-differentially across subsets. A
single database was used. Replication in JADER, VigiBase or EudraVigilance
would establish whether the fold-range generalises.

## 6. Conclusion

The indication-matched comparator is the field's standard answer to confounding
in disproportionality analysis. Enumerated across 44 signals and 580 analyses,
it answers reliably above a matched ROR of 2 and arbitrarily below it, where a
third of verdicts reverse on comparator choice alone and published intervals
understate the uncertainty in 43 of 44 cases. For signals in that range, the
published verdict is better understood as a statement about the analyst's
comparator set than about the drug.

\newpage

![**Figure 1.** Matched reporting odds ratio across every non-empty comparator
subset, 44 signals, 580 analyses. Each span runs from the smallest to the
largest ROR obtained across comparator subsets; the dot marks the full-pool
estimate a conventional study would publish. The shaded band is ROR 1--2.
Signals whose span intersects the band are the signals whose verdict
reverses.](figure1.pdf){width=16.2cm}

\newpage

![**Figure 2.** What predicts instability. (a) Reversal against geometric-mean
matched ROR: perfect one-sided separation at 2.0, with no signal above the cut
reversing. (b) Reversal against the number of contributing reports: no
separation (r = --0.13 between log report count and log fold-range). Filled
points are signals whose verdict reverses across comparator
subsets.](figure2.pdf){width=16.2cm}

\newpage

# Declarations

## Ethics approval

Institutional review board approval was not applicable. This study analysed
only aggregate counts from the FDA Adverse Event Reporting System, a public,
de-identified, openly accessible database, through the openFDA public
application programming interface. No individual case reports, no identifiable
private information and no human participants were involved, and no data were
collected from individuals. Under the United States Common Rule (45 CFR 46.102)
such secondary analysis of publicly available de-identified data does not
constitute human subjects research.

## Reporting guideline

This work follows READUS-PV, the reporting guideline for disproportionality
analyses of individual case safety reports in pharmacovigilance, in its
specification of the data source and version, drug and event definitions,
analysis restrictions, disproportionality measures and signal thresholds, and
in its requirement that findings be presented as hypothesis-generating rather
than causal.

## Funding

This research received no specific grant from any funding agency in the public,
commercial or not-for-profit sectors. The work was carried out by the author
without institutional support.

## Competing interests

The author declares no competing interests.

## Data and code availability

All data analysed in this study are public and were obtained from the openFDA
drug adverse event endpoint (`https://api.fda.gov/drug/event.json`). No
restricted, licensed or privately held data were used. Complete analysis code,
the full result set, the control suite and cached API responses sufficient to
reproduce every number and figure in this manuscript without further network
access are available at https://github.com/royallight1999-jpg/comparator-sensitivity
and archived on Zenodo (https://doi.org/10.5281/zenodo.25190351).

## Use of artificial intelligence

Analysis design, code and manuscript drafting were carried out with AI
assistance (Claude Opus 5 and Claude Opus 5.5, Anthropic). The author
specified the research question, selected the signal panel, the ground-truth
labels and the comparator pools, verified all results against the source data,
and is responsible for the content of this manuscript. AI systems are not
authors and meet no authorship criterion.
