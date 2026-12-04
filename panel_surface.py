#!/usr/bin/env python3
"""Resumable surface run over the expanded panel. Saves after every signal."""
import json, os, sys, traceback
from panel import PANEL
from surface import surface
from pvsignal import api_calls

OUT = "panel_surface.json"
done = {}
if os.path.exists(OUT):
    done = {s["signal"]: s for s in json.load(open(OUT))["surfaces"]}
    print(f"resuming: {len(done)} of {len(PANEL)} signals already computed")

surfaces = list(done.values())
for i, (name, d, pool, pts, truth) in enumerate(PANEL, 1):
    if name in done:
        continue
    try:
        s = surface(name, d, pool, pts)
    except Exception as e:
        print(f"[{i}/{len(PANEL)}] STOP at {name}: {type(e).__name__}: {e}")
        traceback.print_exc(limit=1)
        break
    s["ground_truth"] = truth
    surfaces.append(s)
    v = [x["verdict"] for x in s["subsets"]]
    rors = [x["ror"] for x in s["subsets"] if x["ror"] == x["ror"]]
    flip = len(set(v)) > 1
    print(f"[{i}/{len(PANEL)}] {name:<40} {v.count('signal')}/{len(v)}"
          f"  ROR {min(rors):.2f}-{max(rors):.2f}"
          f"{'  FLIPS' if flip else ''}   (calls so far {api_calls()})")
    json.dump({"surfaces": surfaces}, open(OUT, "w"), indent=2)

print(f"\ncomputed {len(surfaces)}/{len(PANEL)} signals, {api_calls()} new API calls")
