---
title: "READUS-PV reporting checklist"
subtitle: "Below a reporting odds ratio of 2, matched disproportionality verdicts are decided by comparator choice: an analysis of 44 signals in the FDA Adverse Event Reporting System"
author: "Najieb Tarhouni"
date: "13 December 2026"
geometry: a4paper, margin=2cm
fontsize: 10pt
colorlinks: true
---

This checklist follows READUS-PV (Fusaroli et al., *Drug Saf* 2024;47:575--84
and 585--99). Item descriptions below are abbreviated for space; the
authoritative wording is in Table 1 and Table 2 of the statement paper.
Section numbers refer to the submitted manuscript.

Where an item does not apply, the reason is stated rather than the item being
marked complete. This study's unit of analysis is the drug--event *signal* and
the comparator specification applied to it, not the individual case report,
which makes several patient-level items inapplicable by design.

# Main body (Table 1)

| # | Item | Addressed | Where / note |
|---|---|---|---|
| 1a | Identify the study as a disproportionality analysis; name data type and database | Yes | Title names the design ("matched disproportionality verdicts") and the database (FDA Adverse Event Reporting System). The data type (individual case safety reports) and the access route (openFDA) are given in the Abstract Methods and Sect. 2.1. |
| 1b | Name the adverse event and/or drug under study | N/A | No single drug--event pair is under study. The subject is the comparator specification itself, applied across 44 pairs, which are enumerated in Sect. 2.4. |
| 2a | Describe the drug, its use, the event, its frequency, existing knowledge | Partly | Sect. 2.4 describes each signal and the external evidence establishing its causal status. A per-drug clinical background is not given, the study being methodological. |
| 2b | Rationale for the analysis | Yes | Sect. 1, paragraphs 3--4: the matched comparator introduces an analyst-chosen parameter whose influence is not reported. |
| 2c | Why ICSR databases and disproportionality analysis suit the knowledge gap | Yes | Sect. 1, paragraphs 1--2. The gap is a property of the method itself, so it can only be measured on the data the method is applied to. |
| 3 | State objectives covering event, drug, reference group and prespecified hypothesis | Yes | Abstract Objective; Sect. 1, final paragraph. The reference group is the object of study. No directional hypothesis was prespecified. |
| 4a | Identify the design and data type | Yes | Abstract Methods; Sect. 2.5. Full enumeration of comparator subsets over ICSR counts. |
| 4b | Outline the full design including primary, sensitivity and case-by-case analyses | Yes | Sect. 2.3--2.6. The sensitivity analysis *is* the primary analysis: every defensible specification is run rather than one. No case-by-case analysis (see item 10). |
| 5a | Name databases, custodians, coverage and coding dictionaries | Yes | Sect. 2.1: FAERS, custodian the US Food and Drug Administration, accessed through the openFDA public interface; events coded in MedDRA preferred terms. |
| 5b | Give extraction dates and justify all preprocessing | Yes | Sect. 2.1 (21,054,159 reports indexed at extraction; accessed 29 Nov 2026) and Sect. 2.2. Every response retained is archived in the deposited repository. |
| 6a | Describe the study population and restrictions | Yes | Sect. 2.2: analyses restricted to physician, pharmacist and other health-professional reports (`primarysource.qualification` 1--3), with the rationale and the excluded share (46.0% consumer reports). |
| 6b | Describe key variables | Yes | Sect. 2.1 and 2.3: drug fields, event preferred terms, and the 2x2 margins from which each ROR is computed. |
| 6c | Justify drug or event groupings, including ingredients and trade names | Yes | Sect. 2.1: drugs matched across three normalised substance fields rather than free-text product names; event preferred-term bundles given per signal in Sect. 2.4 and in full in the deposited `panel.py`. Sect. 2.1 documents the verification of every term against the live index. |
| 6d | Describe additional data sources and how they interact with the ICSRs | Yes | Sect. 2.4: ground-truth labels are drawn from randomised trials, regulatory reviews and cohort studies [7--10]. They are used only to stratify results and never enter the primary outcome. |
| 7a | Describe descriptive analyses and tests | Yes | Sect. 2.6: proportion of subsets signalling, comparator fold-range, geometric mean, and the ratio of fold-range to confidence-interval width. |
| 7b | Specify the disproportionality measure and signal threshold | Yes | Sect. 2.3: ROR with 95% CI from the log-scale standard error; signal declared when the lower limit exceeds 1 with at least three cases; information component with 2.5th percentile credible limit computed in parallel. |
| 7c | Describe sensitivity analyses and confounding control | Yes | Sect. 2.5--2.6. Confounding by indication is addressed by matched comparators; the study measures how far that control depends on its own specification. |
| 7d | Describe case-by-case methods and causality criteria | N/A | No case-by-case analysis was performed. Only aggregate counts were retrieved; no individual case safety report was accessed (Sect. 2.1, Declarations). |
| 7e | Describe methods for other data sources | Yes | Sect. 2.4: label assignment from external evidence, with the evidence cited per signal. |
| 8a | Report report counts at each stage with exclusion reasons | Partly | Sect. 2.1 (minimum 172 health-professional reports per signal) and Sect. 2.2 (the consumer-report restriction and its size). Per-signal counts for all 580 analyses are in the deposited `panel_surface.json`. No flow diagram is given, the design having no sequential exclusion steps. |
| 8b | Report demographic and clinical characteristics of reports | No | Not available by design. The openFDA count interface returns aggregate totals, not report-level records, and the analysis unit is the signal rather than the patient. This is stated as a limitation in Sect. 4.1 in the context of residual confounding. |
| 9 | Present all results with confidence intervals, plus sensitivity results | Yes | Sect. 3; Table 1; Figs. 1 and 2. All 580 analyses with point estimates and intervals are deposited in `panel_surface.json`. |
| 10 | Present case-by-case results and causality assessment | N/A | Not performed; see item 7d. |
| 11 | Discuss results against objectives and literature, distinguishing expected reactions from emerging signals | Yes | Sect. 4. Signals are stratified throughout by externally established causal status, which is the explicit form this distinction takes here. |
| 12a | Discuss generalisability to the wider population | Yes | Sect. 4.1: single database; replication in JADER, VigiBase or EudraVigilance would establish whether the fold-range generalises. |
| 12b | Discuss clinical relevance | Yes | Sect. 4: the undecidable band below a matched ROR of 2 covers most published psychiatric signals, and three established effects are undetectable against within-class comparators (Sect. 3.6). |
| 12c | Propose further study designs | Yes | Sect. 4.1: wider comparator pools, replication in other ICSR databases, and a larger independently adjudicated anchor panel. |
| 13 | State that disproportionality cannot prove causation or measure incidence; describe specific limitations and mitigation | Yes | Sect. 4.1, first paragraph, states this explicitly. Confounding by indication, notoriety bias and differential ascertainment are each described, with the two failure modes that matching does not remedy (Sect. 4). |
| 14a | Report funding and the sponsor's role | Yes | Declarations, Funding: no specific grant; no sponsor. |
| 14b | Disclose conflicts of interest | Yes | Declarations, Conflicts of interest: none declared. |
| 14c | Declare institutional approvals | Yes | Declarations, Ethics approval: not applicable, with the basis stated (public, de-identified, aggregate data; 45 CFR 46.102). |
| 14d | Statements on data availability, code availability with software version, and protocol registration | Partly | Declarations and Sect. 2.7: data and code are deposited under an MIT licence, with an archive of all 1357 interface responses enabling reproduction without network access. Software requirements (Python 3.10+, scipy) are recorded in the repository. **No protocol was registered in advance.** |

# Abstract (Table 2)

| # | Item | Addressed | Where / note |
|---|---|---|---|
| 1a | State the aim or rationale | Yes | Abstract, Background and Objective. |
| 1b | Specify the event and/or drug | N/A | No single pair; the 44 signals are specified in Sect. 2.4. |
| 1c | Specify the population or setting | Yes | Abstract Methods: health-professional reports in FAERS. |
| 2a | Identify the study as a disproportionality analysis and state the data type | Yes | Abstract Methods. |
| 2b | Name the database and access type | Yes | Abstract Methods: FAERS via openFDA, a public interface requiring no application, registration or key. |
| 2c | Give the timeframe and region | Partly | Abstract reports the indexed total at extraction (21,054,159 reports). The full date range and region are in Sect. 2.1 rather than the abstract, for space. |
| 2d | Specify the disproportionality measure and threshold | Yes | Abstract Methods: ROR; lower 95% confidence limit above 1 with at least three cases. |
| 2e | State whether a case-by-case analysis was performed | No | Not stated in the abstract, for space. Stated in Sect. 2.1 and the Declarations: no individual case safety reports were accessed. |
| 3 | Report main findings with precision, plus a case-by-case summary | Yes | Abstract Results reports the median fold-range with IQR, the reversal count, and the effect-size split. No case-by-case analysis to summarise. |
| 4a | State key conclusions | Yes | Abstract Conclusions. |
| 4b | Acknowledge the analysis is hypothesis-generating or refining | Partly | The abstract states the method is *indeterminate* below ROR 2, which is the paper's hypothesis-refining claim. The explicit hypothesis-generating caveat is in Sect. 4.1 rather than the abstract. |
| 4c | State implications and clinical relevance | Yes | Abstract Conclusions: report the comparator sensitivity surface. |

# Summary

Of the 32 main-body recommendations, 25 are fully addressed, 3 partly, 3 are
not applicable to a methodological study whose unit is the signal rather than
the case report, and 1 is not met. Of the 12 abstract recommendations, 8 are
fully addressed, 2 partly, 1 is not applicable and 1 is not met.

The two unmet items are declared rather than glossed. Item 8b, report-level
demographic and clinical characteristics, is not available: the openFDA count
interface returns aggregate totals only, and no individual case safety report
was accessed. Item 2e, stating in the abstract that no case-by-case analysis
was performed, was omitted for space and is stated in Sect. 2.1 and the
Declarations instead.

Among the partly-addressed items, 14d is worth naming explicitly: data and code
are fully deposited, but no study protocol was registered in advance.
