---
title: "Below a reporting odds ratio of 2, matched disproportionality verdicts are decided by comparator choice: an analysis of 44 signals in the FDA Adverse Event Reporting System"
author: "Najieb Tarhouni"
date: "13 December 2026"
geometry: a4paper, margin=2.5cm
fontsize: 11pt
linestretch: 1.5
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

\vspace{3mm}

**Article type:** Original Research Article

**Running head:** Comparator choice decides matched disproportionality verdicts

\newpage

# Key Points

> **Indication-matched active comparators are the standard remedy for confounding by indication in disproportionality analysis, but the comparator set is an unreported analyst choice.**
>
> **Enumerating every defensible comparator subset for 44 signals (580 matched analyses) moved the reporting odds ratio by a median factor of 1.97 and reversed the signal/null verdict in 15 of 44 signals.**
>
> **Reversal was governed by effect size rather than precision: no signal with a geometric-mean matched ROR at or above 2.0 reversed, while 15 of 22 below 2.0 did. Matched analyses should report the comparator sensitivity surface rather than a single estimate.**

\newpage

# Abstract

**Background.** Disproportionality analyses of spontaneous-report databases are
confounded by indication. The standard remedy is an indication-matched active
comparator, but the comparator set is an analyst choice, reported as a single
specification.

**Objective.** To measure how much of a matched verdict is determined by
comparator-set choice rather than by data.

**Methods.** Forty-four drug--event signals were assembled from the FDA Adverse
Event Reporting System via openFDA (21,054,159 reports), each with a clinically
defensible comparator pool from the same indication. Every non-empty subset was used in turn as the
comparator set, giving 580 matched analyses.
Reporting odds ratios (RORs) were computed within each matched reference set,
restricted to health-professional reports; a signal required a lower 95%
confidence limit above 1 with at least three cases. Signals were labelled from
external evidence as causal (n = 31), non-causal (n = 6) or contested (n = 7);
the primary outcome ignored those labels.

**Results.** Comparator choice moved the point estimate by a median factor of
1.97 (IQR 1.51--3.30) and reversed the verdict in 15 of 44 signals (34%). Reversal was governed by effect size: of 22 signals with a
geometric-mean matched ROR at or above 2.0 none reversed, while 15 of 22 below
2.0 did. Reversal was unrelated to precision (r = --0.13), and in 43 of 44 signals the
comparator-induced range exceeded the reported interval.

**Conclusions.** Matched-comparator disproportionality is indeterminate below a
matched ROR of about 2, where the verdict reflects comparator selection rather
than data. Matched analyses should report the comparator sensitivity surface.

\newpage

# 1 Introduction

Spontaneous-report databases are the main instrument of post-marketing signal
detection, and disproportionality measures are their standard summary: the
reporting odds ratio (ROR) [1], the proportional reporting ratio, and the
Bayesian information component [2]. These compare the share of reports for a
drug that mention an event against the same share among all other drugs in the
database. That reference set mixes every indication and every treated
population, so the comparison is confounded by indication whenever the treated
disease carries its own risk of the event. For psychiatric outcomes the
confounding is severe: patients prescribed smoking-cessation agents,
weight-loss agents or isotretinoin differ from the database average in baseline
psychiatric morbidity for reasons unrelated to the drug.

The recommended correction replaces the reference set with an
indication-matched active comparator. The correction is well motivated and
increasingly expected: the READUS-PV reporting guideline [3, 4] asks authors to
specify the reference group and to justify the comparison, and journals
publishing disproportionality analyses now ask for active-comparator analyses
alongside the crude estimate.

The correction introduces a parameter. Which drugs constitute "the same
indication" is a clinical judgement with a defensible range, and each choice
yields a different reference population. Published studies resolve this by
fixing one comparator set and reporting the resulting estimate with a
confidence interval that describes sampling variability *within* that
specification and is silent about the specification itself.

The size of that silence has not, to our knowledge, been measured. We measure
it by enumeration: for each signal, running every defensible comparator subset
and recording the verdict each produces.

# 2 Methods

## 2.1 Data source

All counts were obtained from the openFDA drug adverse event endpoint
(`https://api.fda.gov/drug/event.json`) [5], which indexed 21,054,159 FAERS
reports at the time of analysis. Counts were read from the `meta.results.total`
field of Lucene queries, so every figure reported here is re-derivable from a
public endpoint without privileged access, application or registration.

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

## 2.2 Analysis restriction

Consumer reports constitute 9,675,768 of 21,054,159 reports (46.0%) and are the
channel through which media attention most directly enters the database. All
matched analyses were restricted to physician, pharmacist and other
health-professional reports (`primarysource.qualification` 1--3). The
restriction was applied uniformly and is not the quantity under study.

## 2.3 Measures

For a 2x2 table of reports with and without the index drug, and with and
without the event, ROR = (a x d)/(b x c) with a 95% confidence interval from
the log-scale standard error [1]. A signal was declared when the lower limit
exceeded 1 with at least three cases, matching current practice. The
information component log2((a + 0.5)/(E + 0.5)) with its 2.5th percentile
credible limit [2] agreed with the ROR criterion throughout. A shrinkage
measure for drug-pair effects [6] was implemented for the control suite.

## 2.4 Signal panel and ground-truth labels

Forty-four signals were drawn from antipsychotics, antidepressants, mood
stabilisers and anticonvulsants, and from drug classes carrying prominent
psychiatric controversies. Labels reflect the strongest available external
evidence, never disproportionality.

*Causal* (n = 31): labelled warnings, mandated monitoring, or randomised
evidence of harm, including clozapine and agranulocytosis, myocarditis, seizure
and ileus; olanzapine and weight gain and diabetes; risperidone and
hyperprolactinaemia; ziprasidone and citalopram and QT prolongation;
aripiprazole and impulse-control disorders; haloperidol and tardive dyskinesia;
lamotrigine and Stevens--Johnson syndrome; valproate and pancreatitis and
hepatic failure; carbamazepine and agranulocytosis; and lithium and nephrogenic
diabetes insipidus and hypothyroidism.

*Non-causal* (n = 6): signals that arose in spontaneous reports and were
subsequently not supported by stronger evidence. A boxed warning for
varenicline and neuropsychiatric events was imposed in 2009 on post-marketing
reports, with no corresponding signal in the trial programme; the EAGLES
randomised trial (8144 smokers randomised to varenicline, nicotine patch,
bupropion or placebo) found no significant increase in moderate-to-severe
neuropsychiatric events and the warning was removed in December 2016 [7, 8]. A
2023 concern over GLP-1 receptor agonists and suicidality, raised from
spontaneous reports, was reviewed by the European Medicines Agency
Pharmacovigilance Risk Assessment Committee, which concluded in April 2024 that
the available evidence does not support a causal association [9]. For
isotretinoin and psychiatric outcomes, a nationwide French cohort and nested
case-time-control study covering essentially all isotretinoin courses dispensed
between 2009 and 2016 found no increased risk of suicide attempt [10].

*Contested* (n = 7): regulatory action taken but causality disputed, including
montelukast, finasteride, oseltamivir, atomoxetine and duloxetine.

## 2.5 Subset enumeration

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

## 2.6 Outcome measures

Per signal: the proportion of subsets yielding a signal; the ratio of largest to
smallest ROR (the *comparator fold-range*); the geometric mean of the extreme
RORs; and the ratio of the fold-range to the confidence-interval fold-width of
the full-pool analysis, that is, the factor by which a conventional report
understates uncertainty. A signal was called *unstable* when subsets disagreed.

## 2.7 Reporting and reproducibility

This study follows the READUS-PV reporting guideline [3, 4]; a completed
checklist is provided as Electronic Supplementary Material. Analysis code, the
complete result set, a control suite and an archive of all 1357 openFDA
responses used are deposited at
`https://github.com/royallight1999-jpg/comparator-sensitivity` and archived
on Zenodo (`https://doi.org/10.5281/zenodo.25190351`). Re-running
reproduces every number and figure in this manuscript with no network access.

# 3 Results

## 3.1 Control suite

Before any comparator analysis the implementation was required to recover known
pharmacology and stay silent on baseless pairs. All eight single-drug positive
controls were detected (clozapine and agranulocytosis, ROR 22.95, 95% CI
21.97--23.97; lithium and nephrogenic diabetes insipidus, ROR 376.10,
334.99--422.24) with no false alarms in two negative controls. All seven
drug-pair positive controls were detected with the shrinkage measure [6]
(linezolid with sertraline and serotonin syndrome, Omega-025 = 2.76) and the
negative control stayed silent.

## 3.2 Comparator choice moves the estimate by a median factor of 1.97

Across 44 signals the ratio of largest to smallest matched ROR had a median of
1.97 (IQR 1.51--3.30), ranging from 1.07 to 11.00. The extreme case, lamotrigine
and Stevens--Johnson syndrome, moved from 1.47 to 16.15 across comparator
subsets, yet signalled in all 15, because the effect is large enough that even
that much specification uncertainty never reaches the decision boundary.
Specification uncertainty matters only relative to the effect it is measuring.

## 3.3 One verdict in three reverses on comparator choice alone

Fifteen of 44 signals (34%) produced both signal and null verdicts across
defensible comparator subsets (Fig. 1). Reversal occurred in every ground-truth
stratum: 11 of 31 causal (35%), 3 of 6 non-causal (50%), 1 of 7 contested
(14%). Median fold-range was highest in the non-causal stratum (4.53 versus
1.91 causal), so the signals already known to be artefacts are also the most
comparator-sensitive.

Semaglutide and suicidality is the clearest case: 15 comparator sets drawn from
the same indication give RORs from 0.59 to 3.10, eight null and seven
signalling, on a question a regulator has reviewed and closed [9]. An analyst
seeking a publishable signal and one seeking reassurance can each find support
in the same database on the same day, neither misreporting their own
specification.

Reversal is not confined to artefacts. Haloperidol and tardive dyskinesia
(0.70--1.95), olanzapine and weight gain (1.01--1.36), quetiapine and
somnolence (0.96--1.47) and levetiracetam and aggression (0.84--1.42) are all
established pharmacology and all reverse. Against aripiprazole alone,
haloperidol appears *protective* against tardive dyskinesia (ROR 0.70, 95% CI
0.62--0.78).

## 3.4 Stability is governed by effect size, not precision

**Table 1** Reversal by effect size.

| Geometric-mean matched ROR | Signals | Reversed |
|---|---|---|
| At or above 2.0 | 22 | 0 (0%) |
| Below 2.0 | 22 | 15 (68%) |

Separation at the cut is perfect in one direction: no signal above a
geometric-mean matched ROR of 2.0 reversed. Seven signals below the cut were
nonetheless stable, five stably null and two stably positive (venlafaxine and
hypertension, ROR 1.43--1.79; citalopram and QT prolongation, 1.09--2.11), both
with unusually narrow fold-ranges of 1.26 and 1.94.

Those two cases indicate why a threshold exists in this region. A surface lies
wholly above ROR = 1 when its lower extreme does, and since the geometric mean
and fold-range determine the extremes, that requires the geometric mean to
exceed the square root of the signal's own fold-range. With a median fold-range
of 1.97 and a third quartile of 3.30, the square root runs from about 1.4 to
1.8, so a geometric mean near 2 is where nearly every surface clears the
boundary. Applied signal by signal the rule agrees with the observed verdict in
41 of 44 cases (93%), with all three disagreements within 0.1 of the boundary,
where the sampling interval rather than the point estimate decides. The
threshold is thus a consequence of the typical size of comparator-induced
uncertainty, not a free-standing constant, and it will move if comparator pools
are drawn more widely than ours.

Precision plays no role (Fig. 2b). The correlation between log report count and
log fold-range was --0.13. Quetiapine and somnolence reversed on 7470 reports;
lithium and nephrogenic diabetes insipidus was unanimous at ROR approximately
190 on 468. Comparator sensitivity is a property of the specification, not the
sample, and does not diminish as a database grows.

## 3.5 Reported intervals understate uncertainty in 43 of 44 signals

The comparator-induced range exceeded the published confidence-interval width
in 43 of 44 signals, by a median factor of 1.6 and up to 9.7. A conventional
matched analysis reports an interval spanning a median factor of 1.17 while an
unreported choice moves the point estimate by a median factor of 1.97. The
interval is not wrong; it answers a narrower question than readers take it to
answer.

## 3.6 Matched comparators blind the method to class effects

Three established effects signalled in **no** comparator subset: clozapine and
seizure (15 subsets, ROR 0.65--0.92), mirtazapine and weight gain (0.73--0.94)
and fluoxetine and sexual dysfunction (0.65--1.06). In each case the
comparators share the adverse effect, so a perfectly matched reference set is
the worst possible choice for detecting it. This is structural rather than an
execution defect, and it is invisible to anyone reading a single matched
estimate.

# 4 Discussion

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
persisted under every subset despite cohort evidence of no increased risk [10].
Isotretinoin is dispensed in the United States under a risk-management
programme with psychiatric monitoring that its comparators do not carry, so the
differential ascertainment producing the signal is attached to the index drug
by regulation. Matching on indication does not match on surveillance intensity.

**Class effects are masked.** Section 3.6 gives three established effects that
no comparator subset detects.

Together these argue for a change in what is reported rather than in what is
computed. A matched analysis should present the distribution of estimates over
the defensible comparator space -- the sensitivity surface -- and the fraction
of that space yielding a signal. Enumeration is cheap: all 580 analyses
required 208 interface calls beyond cache and run in minutes on a mobile
device. Where the surface is unanimous, as for clozapine and myocarditis, the
conclusion is robust and may be stated plainly. Where it splits, as for
semaglutide and suicidality, the honest report is that the data do not decide,
which is more informative than either single estimate an author might otherwise
publish.

A practical rule follows from Table 1. A matched ROR below 2 should be reported
with its comparator surface, or not reported as a verdict at all. We suggest
this as a candidate addition to the reference-group items of READUS-PV [3, 4].

## 4.1 Limitations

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
yields a different surface -- the paper's point rather than an escape from it;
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

# 5 Conclusion

The indication-matched comparator is the field's standard answer to confounding
in disproportionality analysis. Enumerated across 44 signals and 580 analyses,
it answers reliably above a matched ROR of 2 and arbitrarily below it, where a
third of verdicts reverse on comparator choice alone and reported intervals
understate the uncertainty in 43 of 44 cases. For signals in that range, the
published verdict is better understood as a statement about the analyst's
comparator set than about the drug.

\newpage

# Declarations

**Funding.** This research received no specific grant from any funding agency in
the public, commercial or not-for-profit sectors.

**Conflicts of interest.** The author declares no competing interests.

**Ethics approval.** Not applicable. This study analysed only aggregate counts
from the FDA Adverse Event Reporting System, a public, de-identified, openly
accessible database, through the openFDA public application programming
interface. No individual case safety reports, no identifiable private
information and no human participants were involved. Under the United States
Common Rule (45 CFR 46.102) such secondary analysis of publicly available
de-identified data does not constitute human subjects research.

**Consent to participate.** Not applicable.

**Consent for publication.** Not applicable.

**Availability of data and material.** All data are public and were obtained
from the openFDA drug adverse event endpoint. The complete result set and an
archive of all 1357 interface responses used are deposited at
`https://github.com/royallight1999-jpg/comparator-sensitivity` and archived
on Zenodo (`https://doi.org/10.5281/zenodo.25190351`).

**Code availability.** All analysis code is deposited at the same repository
under an MIT licence and archived on Zenodo (`https://doi.org/10.5281/zenodo.25190351`).

**Author contributions.** NT conceived the study, designed the analysis,
selected the signal panel, ground-truth labels and comparator pools, wrote the
analysis code, verified all results against the source data, drafted and
critically revised the manuscript, and approved the submitted version.

**Use of artificial intelligence.** Analysis design, code and manuscript
drafting were carried out with AI assistance (Claude Opus 5 and Claude Opus
5.5, Anthropic). The author specified the research question, selected the
signal panel, the ground-truth labels and the comparator pools, verified all
results against the source data, and is responsible for the content of this
manuscript. AI systems are not authors and meet no authorship criterion.

\newpage

# References

1. van Puijenbroek EP, Bate A, Leufkens HGM, Lindquist M, Orre R, Egberts ACG.
   A comparison of measures of disproportionality for signal detection in
   spontaneous reporting systems for adverse drug reactions. Pharmacoepidemiol
   Drug Saf. 2002;11(1):3--10. https://doi.org/10.1002/pds.668

2. Bate A, Lindquist M, Edwards IR, Olsson S, Orre R, Lansner A, De Freitas RM.
   A Bayesian neural network method for adverse drug reaction signal
   generation. Eur J Clin Pharmacol. 1998;54(4):315--21.
   https://doi.org/10.1007/s002280050466

3. Fusaroli M, Salvo F, Begaud B, AlShammari TM, Bate A, Battini V, et al. The
   reporting of a disproportionality analysis for drug safety signal detection
   using individual case safety reports in pharmacovigilance (READUS-PV):
   development and statement. Drug Saf. 2024;47(6):575--84.
   https://doi.org/10.1007/s40264-024-01421-9

4. Fusaroli M, Salvo F, Begaud B, AlShammari TM, Bate A, Battini V, et al. The
   REporting of A Disproportionality analysis for drUg Safety signal detection
   using individual case safety reports in PharmacoVigilance (READUS-PV):
   explanation and elaboration. Drug Saf. 2024;47(6):585--99.
   https://doi.org/10.1007/s40264-024-01423-7

5. US Food and Drug Administration. openFDA drug adverse event application
   programming interface. https://open.fda.gov/apis/drug/event/. Accessed 29
   Nov 2026.

6. Noren GN, Sundberg R, Bate A, Edwards IR. A statistical methodology for
   drug-drug interaction surveillance. Stat Med. 2008;27(16):3057--70.
   https://doi.org/10.1002/sim.3247

7. Anthenelli RM, Benowitz NL, West R, St Aubin L, McRae T, Lawrence D, et al.
   Neuropsychiatric safety and efficacy of varenicline, bupropion, and nicotine
   patch in smokers with and without psychiatric disorders (EAGLES): a
   double-blind, randomised, placebo-controlled clinical trial. Lancet.
   2016;387(10037):2507--20. https://doi.org/10.1016/S0140-6736(16)30272-0

8. US Food and Drug Administration. FDA drug safety communication: FDA revises
   description of mental health side effects of the stop-smoking medicines
   Chantix (varenicline) and Zyban (bupropion) to reflect clinical trial
   findings. December 2016.
   https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-revises-description-mental-health-side-effects-stop-smoking.
   Accessed 29 Nov 2026.

9. European Medicines Agency. Meeting highlights from the Pharmacovigilance
   Risk Assessment Committee (PRAC), 8--11 April 2024.
   https://www.ema.europa.eu/en/news/meeting-highlights-pharmacovigilance-risk-assessment-committee-prac-8-11-april-2024.
   Accessed 29 Nov 2026.

10. Droitcourt C, Poizeau F, Kerbrat S, Balusson F, Drezen E, Happe A, et al.
    Risk of suicide attempt associated with isotretinoin: a nationwide cohort
    and nested case-time-control study. Int J Epidemiol. 2019;48(5):1623--35.
    https://doi.org/10.1093/ije/dyz093

\newpage

![**Fig. 1** Matched reporting odds ratio across every non-empty comparator subset, 44 signals, 580 analyses. Each span runs from the smallest to the largest ROR obtained across comparator subsets; the dot marks the full-pool estimate a conventional study would report. The shaded band is ROR 1--2. Signals whose span intersects the band are the signals whose verdict reverses.](figure1.pdf){width=16cm}

\newpage

![**Fig. 2** What predicts instability. (a) Reversal against geometric-mean matched ROR: perfect one-sided separation at 2.0, with no signal above the cut reversing. (b) Reversal against the number of contributing reports: no separation (r = --0.13 between log report count and log fold-range). Filled points are signals whose verdict reverses across comparator subsets.](figure2.pdf){width=16cm}
