#!/usr/bin/env python3
"""
Engine validation for pvsignal.

Design: an engine that claims to find unknown drug signals must first
re-find the known ones and stay silent on implausible ones. Every control
below is either a labelled warning (must fire) or pharmacologically
baseless (must not). Counts are public; re-run to reproduce.
"""
from pvsignal import (disproportionality, interaction, drug, reaction,
                      api_calls, dump)

# FAERS codes lithium poisoning under these PTs, not under "lithium toxicity",
# which is not a MedDRA preferred term. PT selection is the main source of
# error in disproportionality studies - verify every term against the data.
TOX = ("toxicity to various agents", "therapeutic agent toxicity", "overdose")

SINGLE_POS = [
    ("clozapine -> agranulocytosis",          "clozapine",       ("agranulocytosis",)),
    ("clozapine -> myocarditis",              "clozapine",       ("myocarditis",)),
    ("olanzapine -> weight increased",        "olanzapine",      ("weight increased",)),
    ("lithium -> hypothyroidism",             "lithium",         ("hypothyroidism",)),
    ("lithium -> nephrogenic diabetes insip.", "lithium",        ("nephrogenic diabetes insipidus",)),
    ("sertraline -> serotonin syndrome",      "sertraline",      ("serotonin syndrome",)),
    ("haloperidol -> tardive dyskinesia",     "haloperidol",     ("tardive dyskinesia",)),
    ("valproate -> hepatic failure",          "valproic acid",   ("hepatic failure",)),
]

SINGLE_NEG = [
    ("lithium -> ingrowing nail",             "lithium",         ("ingrowing nail",)),
    ("clozapine -> tooth discolouration",     "clozapine",       ("tooth discolouration",)),
]

PAIR_POS = [
    ("lithium + hydrochlorothiazide -> toxicity",  "lithium", "hydrochlorothiazide", TOX),
    ("lithium + lisinopril -> toxicity",           "lithium", "lisinopril", TOX),
    ("lithium + ibuprofen -> toxicity",            "lithium", "ibuprofen", TOX),
    ("lithium + candesartan -> toxicity",          "lithium", "candesartan", TOX),
    ("tranylcypromine + sertraline -> serotonin",  "tranylcypromine", "sertraline", ("serotonin syndrome",)),
    ("linezolid + sertraline -> serotonin",        "linezolid", "sertraline", ("serotonin syndrome",)),
    ("clarithromycin + quetiapine -> QT",          "clarithromycin", "quetiapine",
     ("torsade de pointes", "electrocardiogram qt prolonged")),
]

PAIR_NEG = [
    ("lithium + cetirizine -> toxicity",           "lithium", "cetirizine", TOX),
]

# Known interactions that Omega MASKS, because one drug alone already carries
# a high reporting rate for the event and Omega's null is "no worse than the
# riskier drug alone". Documented here so the limitation is explicit.
PAIR_MASKED = [
    ("sertraline + ibuprofen -> GI haemorrhage",   "sertraline", "ibuprofen",
     ("gastrointestinal haemorrhage",)),
    ("clozapine + valproate -> neutropenia",       "clozapine", "valproic acid",
     ("neutropenia", "agranulocytosis")),
]


def section(title):
    print("\n" + "=" * 116)
    print(title)
    print("=" * 116)


def main():
    single, pairs = [], []

    section("A. SINGLE-DRUG POSITIVE CONTROLS   expect: all SIGNAL")
    for lab, d, pts in SINGLE_POS:
        r = disproportionality(lab, drug(d), reaction(*pts))
        single.append(r)
        print(r.row())

    section("B. SINGLE-DRUG NEGATIVE CONTROLS   expect: none SIGNAL")
    for lab, d, pts in SINGLE_NEG:
        r = disproportionality(lab, drug(d), reaction(*pts))
        single.append(r)
        print(r.row())

    section("C. INTERACTION POSITIVE CONTROLS   expect: all INTERACT")
    for lab, a, b, pts in PAIR_POS:
        r = interaction(lab, drug(a), drug(b), reaction(*pts))
        pairs.append(r)
        print(r.row())

    section("D. INTERACTION NEGATIVE CONTROL    expect: silent")
    for lab, a, b, pts in PAIR_NEG:
        r = interaction(lab, drug(a), drug(b), reaction(*pts))
        pairs.append(r)
        print(r.row())

    section("E. KNOWN MASKING CASES             expect: silent (method limitation)")
    for lab, a, b, pts in PAIR_MASKED:
        r = interaction(lab, drug(a), drug(b), reaction(*pts))
        pairs.append(r)
        print(r.row())

    npos = sum(1 for r in single[:len(SINGLE_POS)] if r.signal)
    nneg = sum(1 for r in single[len(SINGLE_POS):] if r.signal)
    ipos = sum(1 for r in pairs[:len(PAIR_POS)] if r.signal)
    ineg = sum(1 for r in pairs[len(PAIR_POS):len(PAIR_POS) + len(PAIR_NEG)] if r.signal)

    section("SUMMARY")
    print(f"  single-drug sensitivity : {npos}/{len(SINGLE_POS)}")
    print(f"  single-drug false alarms: {nneg}/{len(SINGLE_NEG)}")
    print(f"  interaction sensitivity : {ipos}/{len(PAIR_POS)}")
    print(f"  interaction false alarms: {ineg}/{len(PAIR_NEG)}")
    print(f"  new API calls           : {api_calls()}")

    dump(single, "validation_single.json")
    dump(pairs, "validation_interaction.json")


if __name__ == "__main__":
    main()
