Najieb Tarhouni
Independent researcher
najiebtarhouni@gmail.com
ORCID 0009-0006-0682-8011

13 December 2026

The Editors
Drug Safety

Dear Editors,

I am submitting for your consideration an Original Research Article entitled
"Below a reporting odds ratio of 2, matched disproportionality verdicts are
decided by comparator choice: an analysis of 44 signals in the FDA Adverse
Event Reporting System".

The indication-matched active comparator is the field's standard remedy for
confounding by indication in disproportionality analysis, and READUS-PV, which
your journal published, asks authors to specify and justify the reference
group. What no guideline currently asks is how far the verdict depends on which
drugs enter that group. The comparator set is a clinical judgement with a
defensible range, and published studies fix one choice and report a single
estimate with a confidence interval that describes sampling variability within
that choice alone.

This study measures the size of that omission by enumeration. For 44 drug-event
signals I ran every non-empty subset of a defensible comparator pool, giving 580
matched analyses on FAERS via the openFDA public interface. Comparator choice
alone moved the reporting odds ratio by a median factor of 1.97 and reversed the
signal/null verdict in 15 of 44 signals. Reversal was governed by effect size
and not by precision: no signal with a geometric-mean matched ROR at or above
2.0 reversed, while 15 of 22 below 2.0 did, and the correlation between report
count and fold-range was -0.13. In 43 of 44 signals the comparator-induced range
exceeded the reported confidence interval.

Three findings seem to me to bear directly on your readership. Signals already
known to be artefacts, such as varenicline and neuropsychiatric events after
EAGLES, are the most comparator-sensitive of all. Matching on indication does
not match on surveillance intensity, which is why the isotretinoin signal
survives every subset despite nationwide cohort evidence against it. And a
perfectly matched comparator is the worst possible choice for detecting a class
effect: three established adverse effects signalled in no subset at all.

The practical proposal is modest and cheap to adopt: report the comparator
sensitivity surface rather than a single matched estimate, and treat a matched
ROR below 2 as undecided unless the surface is shown. I offer this as a
candidate addition to the reference-group items of READUS-PV.

The work uses only public data. Every number and figure can be reproduced from
the openFDA public endpoint with no application, registration or key, and the
deposited repository includes an archive of all 1357 interface responses used,
so the entire analysis re-runs with no network access at all. The repository is
at https://github.com/royallight1999-jpg/comparator-sensitivity, archived on
Zenodo as https://doi.org/10.5281/zenodo.25190351, and a completed
READUS-PV checklist accompanies the submission as Electronic Supplementary
Material.

The manuscript is original, is not under consideration elsewhere, and contains
no re-used material. I am the sole author and take full responsibility for the
content. Analysis design, code and drafting were carried out with AI assistance,
which is disclosed in full in the Declarations; I specified the research
question, the signal panel, the ground-truth labels and the comparator pools,
and verified all results against the source data.

I am an independent researcher without institutional affiliation, and I would be
glad to answer any question the editorial office may have about provenance or
reproducibility.

Thank you for considering this work.

Yours sincerely,

Najieb Tarhouni
