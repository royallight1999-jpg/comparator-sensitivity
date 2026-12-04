#!/usr/bin/env python3
"""
Comparator sensitivity surface.

A matched-comparator disproportionality analysis has a free parameter that
published studies do not report: which drugs enter the comparator set. This
enumerates every non-empty subset of a clinically defensible comparator pool
and records the verdict each one produces, for signals whose causal status is
already settled by randomised or large matched-cohort evidence.

Efficiency note: within a signal, the index drug's own counts do not depend on
the comparator subset (the index drug is always in the base), so only two of
the four 2x2 margins need refetching per subset.
"""
import json
import math
from itertools import combinations

from pvsignal import count, drug, reaction, AND, HCP, api_calls

Z = 1.959963985


def ror_ci(a, b, c, d):
    if min(a, b, c, d) <= 0:
        return float("nan"), float("nan"), float("nan")
    r = (a * d) / (b * c)
    se = math.sqrt(1 / a + 1 / b + 1 / c + 1 / d)
    return r, math.exp(math.log(r) - Z * se), math.exp(math.log(r) + Z * se)


def surface(name, index_drug, pool, event_pts, restrict=HCP, min_cases=3):
    """Every non-empty comparator subset, at the 'matched + HCP' analysis level."""
    ev = reaction(*event_pts)
    qd = drug(index_drug)

    # constant across subsets: the index drug's own margins
    nd = count(AND(restrict, qd))
    a = count(AND(restrict, qd, ev))
    b = nd - a

    results = []
    for k in range(1, len(pool) + 1):
        for subset in combinations(pool, k):
            base = "(" + " OR ".join([qd] + [drug(x) for x in subset]) + ")"
            tot = count(AND(restrict, base))
            ne = count(AND(restrict, base, ev))
            c = ne - a
            d = tot - nd - c
            r, lo, hi = ror_ci(a, b, c, d)
            results.append({
                "comparators": list(subset),
                "k": k,
                "a": a, "c": c, "n_base": tot,
                "ror": r, "ror_lo": lo, "ror_hi": hi,
                "verdict": "signal" if (a >= min_cases and lo == lo and lo > 1)
                           else "null",
            })
    return {"signal": name, "index_drug": index_drug, "pool": pool,
            "event_pts": list(event_pts), "n_subsets": len(results),
            "subsets": results}


SUICIDALITY = ("suicidal ideation", "suicide attempt", "completed suicide",
               "intentional self-injury", "suicidal behaviour")
DEPRESSION = ("depression", "depressed mood", "major depression")
NEUROPSYCH = SUICIDALITY + DEPRESSION + ("aggression", "psychotic disorder",
                                         "hostility", "abnormal behaviour")
SGA = ["olanzapine", "risperidone", "quetiapine", "aripiprazole"]
MOOD = ["valproic acid", "lamotrigine", "quetiapine", "carbamazepine"]

PANEL = [
    # ground truth: NON-causal (randomised or large matched-cohort evidence)
    ("varenicline -> neuropsychiatric", "varenicline",
     ["nicotine", "bupropion"], NEUROPSYCH, "non-causal"),
    ("varenicline -> suicidality", "varenicline",
     ["nicotine", "bupropion"], SUICIDALITY, "non-causal"),
    ("semaglutide -> suicidality", "semaglutide",
     ["metformin", "empagliflozin", "sitagliptin", "insulin glargine"],
     SUICIDALITY, "non-causal"),
    ("isotretinoin -> depression", "isotretinoin",
     ["doxycycline", "minocycline", "lymecycline"], DEPRESSION, "non-causal"),
    ("isotretinoin -> suicidality", "isotretinoin",
     ["doxycycline", "minocycline", "lymecycline"], SUICIDALITY, "non-causal"),
    # ground truth: causal (labelled, mandated monitoring)
    ("clozapine -> agranulocytosis", "clozapine", SGA,
     ("agranulocytosis",), "causal"),
    ("clozapine -> myocarditis", "clozapine", SGA,
     ("myocarditis",), "causal"),
    ("lithium -> nephrogenic DI", "lithium", MOOD,
     ("nephrogenic diabetes insipidus",), "causal"),
    ("haloperidol -> tardive dyskinesia", "haloperidol", SGA,
     ("tardive dyskinesia",), "causal"),
    ("olanzapine -> weight increased", "olanzapine",
     ["risperidone", "aripiprazole", "ziprasidone", "lurasidone"],
     ("weight increased",), "causal"),
]


def main():
    out, summary = [], []
    for name, d, pool, pts, truth in PANEL:
        s = surface(name, d, pool, pts)
        s["ground_truth"] = truth
        out.append(s)

        verds = [x["verdict"] for x in s["subsets"]]
        rors = [x["ror"] for x in s["subsets"] if x["ror"] == x["ror"]]
        n_sig = verds.count("signal")
        full = next(x for x in s["subsets"] if x["k"] == len(pool))
        unanimous = len(set(verds)) == 1
        summary.append({
            "signal": name, "truth": truth, "n_subsets": len(verds),
            "n_signal": n_sig, "n_null": verds.count("null"),
            "unanimous": unanimous,
            "ror_min": min(rors) if rors else float("nan"),
            "ror_max": max(rors) if rors else float("nan"),
            "full_pool_ror": full["ror"], "full_pool_verdict": full["verdict"],
        })

        print(f"\n{name}   [ground truth: {truth}]")
        print(f"  pool: {', '.join(pool)}   ({len(verds)} non-empty subsets)")
        for x in sorted(s["subsets"], key=lambda y: (y["ror"] if y["ror"] == y["ror"] else 0)):
            r = f"{x['ror']:.2f}" if x["ror"] == x["ror"] else "-"
            lo = f"{x['ror_lo']:.2f}" if x["ror_lo"] == x["ror_lo"] else "-"
            tag = "SIGNAL" if x["verdict"] == "signal" else " null "
            print(f"    {tag}  ROR={r:>8}  lo={lo:>8}   vs {'+'.join(x['comparators'])}")
        print(f"  -> {n_sig}/{len(verds)} subsets give a signal"
              f"{'   (UNANIMOUS)' if unanimous else '   *** VERDICT DEPENDS ON COMPARATOR CHOICE ***'}")

    print("\n" + "=" * 104)
    print("SENSITIVITY SURFACE SUMMARY")
    print("=" * 104)
    print(f"{'signal':<36}{'truth':>11}{'subsets':>9}{'signal':>8}{'null':>6}"
          f"{'ROR min':>10}{'ROR max':>10}  stable?")
    print("-" * 104)
    for s in summary:
        print(f"{s['signal']:<36}{s['truth']:>11}{s['n_subsets']:>9}"
              f"{s['n_signal']:>8}{s['n_null']:>6}"
              f"{s['ror_min']:>10.2f}{s['ror_max']:>10.2f}"
              f"  {'yes' if s['unanimous'] else 'NO'}")
    print("-" * 104)
    unstable = [s for s in summary if not s["unanimous"]]
    print(f"signals whose verdict flips on comparator choice alone: "
          f"{len(unstable)}/{len(summary)}")
    for s in unstable:
        print(f"   - {s['signal']}  ({s['n_signal']} signal / {s['n_null']} null, "
              f"ROR {s['ror_min']:.2f}-{s['ror_max']:.2f})")
    print(f"new API calls: {api_calls()}")

    json.dump({"summary": summary, "surfaces": out},
              open("surface.json", "w"), indent=2)
    print("\nwrote surface.json")


if __name__ == "__main__":
    main()
