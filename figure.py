#!/usr/bin/env python3
"""
Figure 1 - comparator sensitivity surface, full panel (range plot, log axis).
Figure 2 - what predicts instability: effect size, not precision (two strips).
"""
import json, math

C_CAUS, C_NULL, C_CONT = "#f47230", "#257de0", "#00b894"
INK, INK2, GRID, RED = "#191919", "#666666", "#e3e3e3", "#ec4647"
COL = {"causal": C_CAUS, "non-causal": C_NULL, "contested": C_CONT}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def fig1(rows):
    W, L, R, T, B = 1020, 300, 132, 104, 58
    step, PW = 26.5, 1020 - 300 - 132
    H = int(T + step * len(rows) + B)
    PH = step * len(rows)
    XMIN, XMAX = 0.2, 500.0
    TICKS = [0.25, 0.5, 1, 2, 5, 10, 25, 100, 500]
    lx0, lx1 = math.log10(XMIN), math.log10(XMAX)
    x = lambda v: L + PW * (math.log10(v) - lx0) / (lx1 - lx0)

    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" '
         f'height="{H}" font-family="Inter, Helvetica, Arial, sans-serif">',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>']
    a = o.append
    a(f'<text x="24" y="34" font-size="17" font-weight="600" fill="{INK}">'
      f'Every defensible comparator set, for 44 signals</text>')
    a(f'<text x="24" y="56" font-size="12.5" fill="{INK2}">'
      f'Matched reporting odds ratio across all non-empty comparator subsets '
      f'(580 analyses, FAERS via openFDA). Dot = the full-pool estimate a study would publish.</text>')
    lxp = 24
    for lab, col in (("established causation", C_CAUS),
                     ("evidence against causation", C_NULL),
                     ("contested", C_CONT)):
        a(f'<line x1="{lxp}" y1="76" x2="{lxp+20}" y2="76" stroke="{col}" '
          f'stroke-width="2.5" stroke-linecap="round"/>')
        a(f'<circle cx="{lxp+10}" cy="76" r="4.5" fill="{col}" stroke="#fff" stroke-width="2"/>')
        a(f'<text x="{lxp+27}" y="80" font-size="11.5" fill="{INK2}">{lab}</text>')
        lxp += 36 + len(lab) * 6.0

    a(f'<rect x="{x(1):.1f}" y="{T-10}" width="{x(2)-x(1):.1f}" height="{PH+16}" '
      f'fill="#f2a600" opacity="0.10"/>')
    a(f'<text x="{(x(1)+x(2))/2:.1f}" y="{T-16}" font-size="10" fill="{INK2}" '
      f'text-anchor="middle">undecided band</text>')
    for t in TICKS:
        xp, em = x(t), (t == 1)
        a(f'<line x1="{xp:.1f}" y1="{T-10}" x2="{xp:.1f}" y2="{T+PH+8}" '
          f'stroke="{INK2 if em else GRID}" stroke-width="{1.5 if em else 1}"/>')
        w = ' font-weight="600"' if em else ''
        a(f'<text x="{xp:.1f}" y="{T+PH+26}" font-size="11" fill="{INK if em else INK2}" '
          f'text-anchor="middle"{w}>{t:g}</text>')
    a(f'<text x="{L+PW/2:.1f}" y="{H-14}" font-size="11.5" fill="{INK2}" '
      f'text-anchor="middle">matched reporting odds ratio (log scale)</text>')
    a(f'<text x="{W-R+14}" y="{T-16}" font-size="10" fill="{INK2}">subsets signalling</text>')

    for i, r in enumerate(rows):
        y = T + step * (i + 0.5)
        col = COL[r["truth"]]
        x1, x2, xp = x(max(r["lo"], XMIN)), x(min(r["hi"], XMAX)), x(r["pub_ror"])
        a(f'<text x="{L-16}" y="{y+4:.1f}" font-size="11.5" fill="{INK}" '
          f'text-anchor="end">{esc(r["signal"].replace(" -> "," → "))}</text>')
        a(f'<line x1="{x1:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y:.1f}" stroke="{col}" '
          f'stroke-width="2" stroke-linecap="round"/>')
        for xc in (x1, x2):
            a(f'<line x1="{xc:.1f}" y1="{y-4.5:.1f}" x2="{xc:.1f}" y2="{y+4.5:.1f}" '
              f'stroke="{col}" stroke-width="2" stroke-linecap="round"/>')
        a(f'<circle cx="{xp:.1f}" cy="{y:.1f}" r="4.5" fill="{col}" stroke="#fff" stroke-width="2"/>')
        frac = f'{r["n_sig"]}/{r["n_sub"]}'
        a(f'<text x="{W-R+14}" y="{y+4:.1f}" font-size="11" '
          f'fill="{INK if r["flips"] else INK2}"'
          f'{" font-weight=\"600\"" if r["flips"] else ""}>{frac}</text>')
        if r["flips"]:
            a(f'<text x="{W-R+56}" y="{y+4:.1f}" font-size="10.5" fill="{RED}">flips</text>')
    a("</svg>")
    open("figure1.svg", "w").write("\n".join(o))


def fig2(rows):
    W, H = 980, 400
    PT, PB = 92, 70
    PH = H - PT - PB
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" '
         f'height="{H}" font-family="Inter, Helvetica, Arial, sans-serif">',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>']
    a = o.append
    a(f'<text x="24" y="34" font-size="17" font-weight="600" fill="{INK}">'
      f'Effect size decides stability. Sample size does not.</text>')
    a(f'<text x="24" y="56" font-size="12.5" fill="{INK2}">'
      f'Each point is one of 44 signals. Filled = the verdict flips across comparator subsets.</text>')

    panels = [
        ("matched ROR (geometric mean, log)", "gm", 0.4, 400,
         [0.5, 1, 2, 5, 20, 100, 400], 2.0),
        ("reports contributing (log)", "a", 100, 10000,
         [100, 300, 1000, 3000, 10000], None),
    ]
    pw = (W - 150) / 2
    for pi, (title, key, vmin, vmax, ticks, cut) in enumerate(panels):
        ox = 64 + pi * (pw + 40)
        l0, l1 = math.log10(vmin), math.log10(vmax)
        X = lambda v: ox + pw * (math.log10(min(max(v, vmin), vmax)) - l0) / (l1 - l0)
        a(f'<text x="{ox}" y="{PT-22}" font-size="12" font-weight="600" fill="{INK}">'
          f'{"a" if pi==0 else "b"}</text>')
        a(f'<line x1="{ox}" y1="{PT+PH}" x2="{ox+pw}" y2="{PT+PH}" stroke="{GRID}" stroke-width="1"/>')
        for t in ticks:
            a(f'<line x1="{X(t):.1f}" y1="{PT}" x2="{X(t):.1f}" y2="{PT+PH}" '
              f'stroke="{GRID}" stroke-width="1"/>')
            a(f'<text x="{X(t):.1f}" y="{PT+PH+20}" font-size="10.5" fill="{INK2}" '
              f'text-anchor="middle">{t:g}</text>')
        a(f'<text x="{ox+pw/2:.1f}" y="{PT+PH+44}" font-size="11.5" fill="{INK2}" '
          f'text-anchor="middle">{title}</text>')
        if cut:
            a(f'<line x1="{X(cut):.1f}" y1="{PT-6}" x2="{X(cut):.1f}" y2="{PT+PH+4}" '
              f'stroke="{RED}" stroke-width="1.5" stroke-dasharray="4 3"/>')
            a(f'<text x="{X(cut)+6:.1f}" y="{PT-12}" font-size="10.5" fill="{RED}">ROR = 2</text>')
            a(f'<text x="{X(cut)-6:.1f}" y="{PT-12}" font-size="10.5" fill="{RED}" '
              f'text-anchor="end">15/22 flip</text>')
            a(f'<text x="{ox+pw-2:.1f}" y="{PT-12}" font-size="10.5" fill="{INK2}" '
              f'text-anchor="end">0/22 flip</text>')
        # two rows: flips on top, stable below
        for r in rows:
            yr = PT + PH * (0.3 if r["flips"] else 0.72)
            jit = (hash(r["signal"]) % 17 - 8) * 1.5
            col = COL[r["truth"]]
            fill = col if r["flips"] else "#ffffff"
            a(f'<circle cx="{X(r[key]):.1f}" cy="{yr+jit:.1f}" r="5" fill="{fill}" '
              f'stroke="{col}" stroke-width="1.8"/>')
        a(f'<text x="{ox-8}" y="{PT+PH*0.3+4:.1f}" font-size="10.5" fill="{INK2}" '
          f'text-anchor="end">flips</text>')
        a(f'<text x="{ox-8}" y="{PT+PH*0.72+4:.1f}" font-size="10.5" fill="{INK2}" '
          f'text-anchor="end">stable</text>')
    lxp = 560
    for lab, col in (("causal", C_CAUS), ("non-causal", C_NULL), ("contested", C_CONT)):
        a(f'<circle cx="{lxp}" cy="52" r="5" fill="{col}" stroke="{col}" stroke-width="1.8"/>')
        a(f'<text x="{lxp+10}" y="56" font-size="11" fill="{INK2}">{lab}</text>')
        lxp += 24 + len(lab) * 6.2
    a(f'<text x="24" y="{H-14}" font-size="11" fill="{INK2}">'
      f'(a) perfect one-sided separation at a matched ROR of 2. '
      f'(b) no separation by report count: r = -0.13 between log cases and log fold-range.</text>')
    a("</svg>")
    open("figure2.svg", "w").write("\n".join(o))


if __name__ == "__main__":
    rows = json.load(open("panel_summary.json"))
    fig1(rows)
    fig2(rows)
    print(f"wrote figure1.svg ({len(rows)} rows) and figure2.svg")
