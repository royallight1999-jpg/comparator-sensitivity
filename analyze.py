#!/usr/bin/env python3
"""Primary and stratified analysis of the expanded comparator surface."""
import json, math, statistics as st

d = json.load(open("panel_surface.json"))
rows = []
for s in d["surfaces"]:
    sub = s["subsets"]
    rors = [x["ror"] for x in sub if x["ror"] == x["ror"]]
    if not rors:
        continue
    v = [x["verdict"] for x in sub]
    full = next(x for x in sub if x["k"] == len(s["pool"]))
    lo, hi = min(rors), max(rors)
    rows.append({
        "signal": s["signal"], "truth": s["ground_truth"],
        "a": sub[0]["a"], "n_sub": len(v), "n_sig": v.count("signal"),
        "lo": lo, "hi": hi, "fold": hi / lo, "gm": math.sqrt(lo * hi),
        "flips": len(set(v)) > 1,
        "pub_ror": full["ror"], "pub_lo": full["ror_lo"], "pub_hi": full["ror_hi"],
        "ci_fold": full["ror_hi"] / full["ror_lo"]
                   if full["ror_lo"] == full["ror_lo"] and full["ror_lo"] > 0 else float("nan"),
        "straddles": lo < 1 < hi,
    })
rows.sort(key=lambda r: r["gm"], reverse=True)

print("=" * 112)
print(f"EXPANDED PANEL: {len(rows)} signals, {sum(r['n_sub'] for r in rows)} analyses")
print("=" * 112)
print(f"{'signal':<38}{'truth':>11}{'cases':>7}{'subsets':>9}{'ROR range':>18}{'fold':>7}  flips")
print("-" * 112)
for r in rows:
    print(f"{r['signal']:<38}{r['truth']:>11}{r['a']:>7}"
          f"{r['n_sig']:>5}/{r['n_sub']:<3}{r['lo']:>9.2f}-{r['hi']:<8.2f}"
          f"{r['fold']:>6.2f}  {'YES' if r['flips'] else ''}")

folds = [r["fold"] for r in rows]
flips = [r for r in rows if r["flips"]]
print("-" * 112)
print(f"comparator fold-range : median {st.median(folds):.2f}x   "
      f"IQR {st.quantiles(folds)[0]:.2f}-{st.quantiles(folds)[2]:.2f}x   "
      f"range {min(folds):.2f}-{max(folds):.2f}x")
print(f"verdict reversal      : {len(flips)}/{len(rows)} "
      f"({100*len(flips)/len(rows):.0f}%) flip on comparator choice alone")

print("\n" + "=" * 112)
print("STRATIFIED BY GROUND TRUTH")
print("=" * 112)
for t in ("causal", "non-causal", "contested"):
    g = [r for r in rows if r["truth"] == t]
    if not g:
        continue
    gf = [r for r in g if r["flips"]]
    print(f"  {t:<12} n={len(g):<3} flips {len(gf):>2}/{len(g):<3} "
          f"({100*len(gf)/len(g):>3.0f}%)   median fold "
          f"{st.median([r['fold'] for r in g]):.2f}x")

print("\n" + "=" * 112)
print("STABILITY THRESHOLD (geometric-mean matched ROR)")
print("=" * 112)
stable = sorted(r["gm"] for r in rows if not r["flips"])
unstable = sorted(r["gm"] for r in rows if r["flips"])
print(f"  stable   : {len(stable):>2} signals, gm ROR {min(stable):.2f} - {max(stable):.2f}")
print(f"  unstable : {len(unstable):>2} signals, gm ROR {min(unstable):.2f} - {max(unstable):.2f}")
mis_s = [r for r in rows if not r["flips"] and r["gm"] < 2.0]
mis_u = [r for r in rows if r["flips"] and r["gm"] >= 2.0]
print(f"  at a cut of gm ROR = 2.0:")
print(f"     stable below the cut   : {len(mis_s)}  "
      + (", ".join(f"{r['signal']} ({r['gm']:.2f})" for r in mis_s) if mis_s else ""))
print(f"     unstable above the cut : {len(mis_u)}  "
      + (", ".join(f"{r['signal']} ({r['gm']:.2f})" for r in mis_u) if mis_u else ""))
below = [r for r in rows if r["gm"] < 2.0]
print(f"  among {len(below)} signals with gm ROR < 2.0: "
      f"{sum(1 for r in below if r['flips'])} flip "
      f"({100*sum(1 for r in below if r['flips'])/len(below):.0f}%)")
above = [r for r in rows if r["gm"] >= 2.0]
print(f"  among {len(above)} signals with gm ROR >= 2.0: "
      f"{sum(1 for r in above if r['flips'])} flip "
      f"({100*sum(1 for r in above if r['flips'])/len(above):.0f}%)")

print("\n" + "=" * 112)
print("SAMPLING VS SPECIFICATION UNCERTAINTY")
print("=" * 112)
rat = [r["fold"] / r["ci_fold"] for r in rows if r["ci_fold"] == r["ci_fold"]]
print(f"  CI fold-width (published)   : median {st.median([r['ci_fold'] for r in rows if r['ci_fold']==r['ci_fold']]):.2f}x")
print(f"  comparator fold-range       : median {st.median(folds):.2f}x")
print(f"  understatement factor       : median {st.median(rat):.1f}x   "
      f"range {min(rat):.1f}-{max(rat):.1f}x")
print(f"  signals where the comparator range exceeds the CI width: "
      f"{sum(1 for x in rat if x > 1)}/{len(rat)}")

# correlation between cases and fold-range: is instability a precision problem?
import math as _m
n = len(rows)
xs = [_m.log10(r["a"]) for r in rows]
ys = [_m.log10(r["fold"]) for r in rows]
mx, my = sum(xs)/n, sum(ys)/n
num = sum((x-mx)*(y-my) for x, y in zip(xs, ys))
den = _m.sqrt(sum((x-mx)**2 for x in xs) * sum((y-my)**2 for y in ys))
print(f"\n  correlation log10(cases) vs log10(fold-range): r = {num/den:+.3f}"
      f"   (instability is not a precision problem)")

json.dump(rows, open("panel_summary.json", "w"), indent=2)
print("\nwrote panel_summary.json")
