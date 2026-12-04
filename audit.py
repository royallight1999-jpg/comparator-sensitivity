#!/usr/bin/env python3
"""
Comparator audit of published FAERS psychiatric safety signals.

Design: signals whose causal status has since been settled by randomised
trials or large matched cohorts serve as anchors. If tightening the
reference set collapses the signals known to be non-causal while leaving
the signals known to be causal intact, the procedure discriminates
artefact from pharmacology, and can then be applied where the truth is
not yet known.
"""
from pvsignal import audit, verdict, api_calls, dump

# ---------------------------------------------------------------- PT bundles
SUICIDALITY = ("suicidal ideation", "suicide attempt", "completed suicide",
               "intentional self-injury", "suicidal behaviour")
DEPRESSION = ("depression", "depressed mood", "major depression")
NEUROPSYCH = SUICIDALITY + DEPRESSION + ("aggression", "psychotic disorder",
                                         "hostility", "abnormal behaviour")

# ------------------------------------------------- anchors: known NON-causal
# Each entered the literature through spontaneous reports and was later
# refuted: varenicline by the EAGLES randomised trial (boxed warning removed
# 2016), GLP-1 agonists by the EMA PRAC review of April 2024 and large EHR
# cohorts, isotretinoin by nationwide cohort and meta-analytic data.
KNOWN_NULL = [
    ("varenicline -> neuropsychiatric events", "varenicline",
     ["nicotine", "bupropion"], NEUROPSYCH),
    ("varenicline -> suicidality", "varenicline",
     ["nicotine"], SUICIDALITY),
    ("semaglutide -> suicidality", "semaglutide",
     ["metformin", "empagliflozin", "dapagliflozin", "sitagliptin",
      "insulin glargine"], SUICIDALITY),
    ("liraglutide -> suicidality", "liraglutide",
     ["metformin", "empagliflozin", "dapagliflozin", "sitagliptin",
      "insulin glargine"], SUICIDALITY),
    ("isotretinoin -> depression", "isotretinoin",
     ["doxycycline", "minocycline", "lymecycline"], DEPRESSION),
    ("isotretinoin -> suicidality", "isotretinoin",
     ["doxycycline", "minocycline", "lymecycline"], SUICIDALITY),
]

# ----------------------------------------------------- anchors: known causal
# Established pharmacology with mandated monitoring or labelled warnings.
KNOWN_REAL = [
    ("clozapine -> agranulocytosis", "clozapine",
     ["olanzapine", "risperidone", "quetiapine", "aripiprazole"],
     ("agranulocytosis",)),
    ("clozapine -> myocarditis", "clozapine",
     ["olanzapine", "risperidone", "quetiapine", "aripiprazole"],
     ("myocarditis",)),
    ("lithium -> nephrogenic diabetes insipidus", "lithium",
     ["valproic acid", "lamotrigine", "quetiapine", "carbamazepine"],
     ("nephrogenic diabetes insipidus",)),
    ("haloperidol -> tardive dyskinesia", "haloperidol",
     ["olanzapine", "risperidone", "quetiapine", "aripiprazole"],
     ("tardive dyskinesia",)),
    ("olanzapine -> weight increased", "olanzapine",
     ["risperidone", "aripiprazole", "ziprasidone", "lurasidone"],
     ("weight increased",)),
]


def run(panel, title):
    print("\n" + "#" * 100)
    print(f"# {title}")
    print("#" * 100)
    rows, summary = [], []
    for name, d, comps, pts in panel:
        res = audit(name, d, comps, pts)
        v = verdict(res)
        rows.extend(res)
        summary.append((name, v, res[0].ror, res[-1].ror,
                        res[0].signal_present, res[-1].signal_present))
        print(f"\n{name}")
        print(f"  comparators: {', '.join(comps)}")
        for r in res:
            print(r.row())
        print(f"  => {v}")
    return rows, summary


def main():
    all_rows, s_null = [], []
    r1, s_null = run(KNOWN_NULL, "A. ANCHORS WITH KNOWN NON-CAUSAL STATUS "
                                 "(expect: COLLAPSES)")
    r2, s_real = run(KNOWN_REAL, "B. ANCHORS WITH KNOWN CAUSAL STATUS "
                                 "(expect: PERSISTS)")
    all_rows = r1 + r2

    print("\n" + "=" * 100)
    print("DISCRIMINATION SUMMARY")
    print("=" * 100)
    print(f"{'signal':<46}{'crude':>10}{'strictest':>12}  verdict")
    print("-" * 100)
    for name, v, r0, rN, f0, fN in s_null + s_real:
        c = f"{r0:.2f}" if r0 == r0 else "-"
        s = f"{rN:.2f}" if rN == rN else "-"
        print(f"{name:<46}{c:>10}{s:>12}  {v}")

    ok_null = sum(1 for _, v, *_ in s_null if v in ("COLLAPSES", "absent from the start"))
    ok_real = sum(1 for _, v, *_ in s_real if v == "PERSISTS")
    print("-" * 100)
    print(f"known non-causal correctly collapsed : {ok_null}/{len(s_null)}")
    print(f"known causal correctly preserved     : {ok_real}/{len(s_real)}")
    print(f"new API calls                        : {api_calls()}")

    dump(all_rows, "audit_anchors.json")


if __name__ == "__main__":
    main()
