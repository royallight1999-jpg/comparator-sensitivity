#!/usr/bin/env python3
"""
pvsignal — disproportionality & drug-drug-interaction signal detection on openFDA (FAERS).

Implements:
  ROR  : reporting odds ratio + 95% CI (Lower limit > 1 and n>=3 => signal)
  PRR  : proportional reporting ratio + chi-square
  IC   : information component (BCPNN), IC025 credible limit
  Omega: Noren shrinkage interaction measure for drug-pair effects, Omega025

All counts come from openFDA `meta.results.total`, so every number here is
re-derivable by anyone hitting the same public endpoint. Results are cached
on disk so a re-run costs no API calls.

No API key needed (240 req/min, 1000 req/day). Set OPENFDA_KEY to raise limits.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import sys
import time
import urllib.parse
import urllib.request
from dataclasses import dataclass, asdict
from pathlib import Path

API = "https://api.fda.gov/drug/event.json"
CACHE = Path(__file__).resolve().parent / ".cache"
CACHE.mkdir(exist_ok=True)
KEY = os.environ.get("OPENFDA_KEY", "")

# serious-outcome restriction: drop this to widen
DEFAULT_FILTERS: list[str] = []

_calls = 0


# ------------------------------------------------------------------ transport

def _get(params: dict) -> dict:
    global _calls
    if KEY:
        params = {**params, "api_key": KEY}
    url = f"{API}?{urllib.parse.urlencode(params)}"
    h = hashlib.sha256(url.replace(KEY, "") .encode()).hexdigest()[:24]
    cf = CACHE / f"{h}.json"
    if cf.exists():
        return json.loads(cf.read_text())
    for attempt in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "pvsignal/1.0"})
            with urllib.request.urlopen(req, timeout=60) as r:
                data = json.loads(r.read().decode())
            _calls += 1
            cf.write_text(json.dumps(data))
            time.sleep(0.3)
            return data
        except urllib.error.HTTPError as e:
            if e.code == 404:  # openFDA returns 404 for zero hits
                data = {"meta": {"results": {"total": 0}}}
                cf.write_text(json.dumps(data))
                return data
            if e.code in (429, 500, 502, 503) and attempt < 4:
                time.sleep(2 ** attempt * 2)
                continue
            raise
        except (urllib.error.URLError, TimeoutError):
            if attempt < 4:
                time.sleep(2 ** attempt * 2)
                continue
            raise
    raise RuntimeError("unreachable")


def count(query: str) -> int:
    """Number of FAERS reports matching a Lucene query."""
    q = query if query.strip() else "*:*"
    return int(_get({"search": q, "limit": 1})["meta"]["results"]["total"])


def api_calls() -> int:
    return _calls


# ------------------------------------------------------------------ query DSL

def drug(name: str) -> str:
    """Match a substance across the normalized and raw drug fields."""
    n = name.lower().replace('"', "")
    return (
        f'(patient.drug.openfda.generic_name:"{n}"'
        f' OR patient.drug.activesubstance.activesubstancename:"{n}"'
        f' OR patient.drug.openfda.substance_name:"{n}")'
    )


def nodrug(name: str) -> str:
    return f"NOT {drug(name)}"


def reaction(*pts: str) -> str:
    """Match any of the given MedDRA preferred terms."""
    inner = " OR ".join(f'patient.reaction.reactionmeddrapt:"{p.lower()}"' for p in pts)
    return f"({inner})"


def AND(*parts: str) -> str:
    return " AND ".join(p for p in parts if p)


# ------------------------------------------------------------------ statistics

def _ln_ci(point_ln: float, se: float, z: float = 1.959963985) -> tuple[float, float]:
    return math.exp(point_ln - z * se), math.exp(point_ln + z * se)


@dataclass
class Disprop:
    label: str
    a: int          # drug + event
    b: int          # drug, other events
    c: int          # other drugs + event
    d: int          # other drugs, other events
    ror: float
    ror_lo: float
    ror_hi: float
    prr: float
    prr_lo: float
    prr_hi: float
    chi2: float
    ic: float
    ic025: float
    signal: bool

    def row(self) -> str:
        flag = "SIGNAL" if self.signal else "  --  "
        return (
            f"{flag}  {self.label:<52} n={self.a:>6}  "
            f"ROR={self.ror:>7.2f} [{self.ror_lo:>6.2f},{self.ror_hi:>8.2f}]  "
            f"PRR={self.prr:>6.2f}  chi2={self.chi2:>9.1f}  IC025={self.ic025:>6.2f}"
        )


def disproportionality(label: str, q_drug: str, q_event: str,
                       base: str = "", min_cases: int = 3) -> Disprop:
    """2x2 case/non-case analysis. `base` restricts the whole reference set."""
    tot = count(AND(base)) if base else count("*:*")
    nd = count(AND(base, q_drug))
    ne = count(AND(base, q_event))
    a = count(AND(base, q_drug, q_event))
    b, c = nd - a, ne - a
    d = tot - nd - ne + a
    if min(a, b, c, d) < 0:
        raise ValueError(f"inconsistent margins for {label}")

    # ROR
    if a and b and c and d:
        ror = (a * d) / (b * c)
        se = math.sqrt(1 / a + 1 / b + 1 / c + 1 / d)
        lo, hi = _ln_ci(math.log(ror), se)
    else:
        ror, lo, hi = float("nan"), float("nan"), float("nan")

    # PRR
    if (a + b) and (c + d) and (c + d) and c:
        prr = (a / (a + b)) / (c / (c + d))
        se_p = math.sqrt(1 / a - 1 / (a + b) + 1 / c - 1 / (c + d))
        plo, phi = _ln_ci(math.log(prr), se_p)
    else:
        prr, plo, phi = float("nan"), float("nan"), float("nan")

    # Yates chi-square
    n = a + b + c + d
    exp_a = (a + b) * (a + c) / n if n else 0
    chi2 = 0.0
    if n and exp_a:
        num = abs(a * d - b * c) - n / 2
        chi2 = (n * num * num) / ((a + b) * (c + d) * (a + c) * (b + d)) if num > 0 else 0.0

    # IC / BCPNN with unit prior
    e = (a + b) * (a + c) / n if n else 0
    ic = math.log2((a + 0.5) / (e + 0.5)) if n else float("nan")
    var_ic = (1 / math.log(2) ** 2) * (1 / (a + 0.5) + 1 / (e + 0.5)) if n else float("inf")
    ic025 = ic - 1.959963985 * math.sqrt(var_ic) if n else float("nan")

    sig = bool(a >= min_cases and lo == lo and lo > 1 and ic025 > 0)
    return Disprop(label, a, b, c, d, ror, lo, hi, prr, plo, phi, chi2, ic, ic025, sig)


@dataclass
class Interaction:
    label: str
    n11: int        # A + B + event
    n_ab: int       # A + B reports
    f10: float      # P(event | A, not B)
    f01: float      # P(event | B, not A)
    f00: float      # P(event | neither)
    expected: float
    omega: float
    omega025: float
    ror_ab: float   # ROR of the pair vs neither
    signal: bool

    def row(self) -> str:
        flag = "INTERACT" if self.signal else "   --   "
        return (
            f"{flag}  {self.label:<50} n111={self.n11:>5}  "
            f"exp={self.expected:>8.1f}  O={self.omega:>6.2f}  "
            f"O025={self.omega025:>6.2f}  RORpair={self.ror_ab:>7.2f}"
        )


def interaction(label: str, q_a: str, q_b: str, q_event: str,
                base: str = "", min_cases: int = 3,
                alpha: float = 0.5, beta: float = 0.5) -> Interaction:
    """
    Noren et al. (2008) shrinkage Omega for a drug-pair effect.

      E111  = n11 * max(f10, f01)
      Omega = log2( (n111 + alpha) / (E111 + beta) )

    f10 = P(event | A without B), f01 = P(event | B without A). The null is
    that the pair carries no more risk than the riskier drug alone, so
    Omega025 > 0 flags excess reporting attributable to the combination.
    Omega025 is the 2.5th percentile of the Gamma(alpha+n111, beta+E111)
    posterior on the relative reporting rate.
    """
    na_b = AND(base, q_a, f"NOT {q_b}")
    nb_a = AND(base, q_b, f"NOT {q_a}")
    nab = AND(base, q_a, q_b)
    nnone = AND(base, f"NOT {q_a}", f"NOT {q_b}")

    n_ab = count(nab)
    n11 = count(AND(nab, q_event))
    n_a = count(na_b)
    n_a_e = count(AND(na_b, q_event))
    n_b = count(nb_a)
    n_b_e = count(AND(nb_a, q_event))
    n_0 = count(nnone)
    n_0_e = count(AND(nnone, q_event))

    f10 = n_a_e / n_a if n_a else 0.0
    f01 = n_b_e / n_b if n_b else 0.0
    f00 = n_0_e / n_0 if n_0 else 0.0

    expected = n_ab * max(f10, f01)
    if not n_ab or expected <= 0:
        return Interaction(label, n11, n_ab, f10, f01, f00, expected,
                           float("nan"), float("nan"), float("nan"), False)

    omega = math.log2((n11 + alpha) / (expected + beta))
    # 2.5th percentile of the Gamma-Poisson shrinkage posterior on lambda
    from scipy.stats import gamma as _gamma
    lo = _gamma.ppf(0.025, alpha + n11, scale=1.0 / (beta + expected))
    omega025 = math.log2(lo) if lo > 0 else float("-inf")

    # crude pair-vs-neither ROR for context
    a, b = n11, n_ab - n11
    c, d = n_0_e, n_0 - n_0_e
    ror_ab = (a * d) / (b * c) if (b and c and a) else float("nan")

    sig = bool(n11 >= min_cases and omega025 > 0)
    return Interaction(label, n11, n_ab, f10, f01, f00, expected,
                       omega, omega025, ror_ab, sig)


# ------------------------------------------------------------------ reporting

def dump(rows, path: str):
    out = [asdict(r) for r in rows]
    Path(path).write_text(json.dumps(out, indent=2))
    print(f"\nwrote {path}  ({len(out)} rows, {api_calls()} new API calls)")


if __name__ == "__main__":
    print(f"total FAERS reports reachable: {count('*:*'):,}")


# ------------------------------------------------------- comparator machinery

# openFDA report-provenance filters (verified against the live index)
HCP = "(primarysource.qualification:1 OR primarysource.qualification:2 " \
      "OR primarysource.qualification:3)"
PHYS_PHARM = "(primarysource.qualification:1 OR primarysource.qualification:2)"
SPONTANEOUS = "reporttype:1"
CONSUMER = "primarysource.qualification:5"


def anyof(names) -> str:
    """Query matching any drug in a list."""
    return "(" + " OR ".join(drug(n) for n in names) + ")"


def matched_base(index_drug: str, comparators) -> str:
    """
    Indication-matched reference set: the index drug plus active comparators
    sharing its indication. Restricting the whole analysis to this union
    replaces the 'all other drugs in FAERS' reference, which mixes every
    indication and every population in the database.
    """
    return "(" + " OR ".join([drug(index_drug)] + [drug(c) for c in comparators]) + ")"


@dataclass
class Audited:
    signal: str
    analysis: str
    a: int
    ror: float
    ror_lo: float
    ror_hi: float
    ic025: float
    signal_present: bool

    def row(self) -> str:
        flag = "SIGNAL " if self.signal_present else "  null "
        lo = f"{self.ror_lo:.2f}" if self.ror_lo == self.ror_lo else "   - "
        hi = f"{self.ror_hi:.2f}" if self.ror_hi == self.ror_hi else "   - "
        ror = f"{self.ror:.2f}" if self.ror == self.ror else "   - "
        return (f"  {flag} {self.analysis:<26} n={self.a:>6}  "
                f"ROR={ror:>8}  [{lo:>7}, {hi:>8}]  IC025={self.ic025:>6.2f}")


def audit(name: str, index_drug: str, comparators, event_pts,
          min_cases: int = 3) -> list[Audited]:
    """
    Run one signal through five nested analyses. A signal that is an artefact
    of the reference set collapses as the reference is tightened; a
    pharmacologically real one persists.

      1 crude                  index drug vs every other drug in FAERS
      2 crude, HCP only        same, excluding consumer and lawyer reports
      3 indication-matched     vs active comparators for the same indication
      4 matched, HCP only      both of the above
      5 matched, HCP, spont.   adds the spontaneous-report restriction
    """
    ev = reaction(*event_pts)
    mb = matched_base(index_drug, comparators)
    qd = drug(index_drug)

    plans = [
        ("1 crude", ""),
        ("2 crude + HCP", HCP),
        ("3 indication-matched", mb),
        ("4 matched + HCP", AND(mb, HCP)),
        ("5 matched + HCP + spont", AND(mb, HCP, SPONTANEOUS)),
    ]
    out = []
    for lab, base in plans:
        r = disproportionality(name, qd, ev, base=base, min_cases=min_cases)
        out.append(Audited(name, lab, r.a, r.ror, r.ror_lo, r.ror_hi,
                           r.ic025, r.signal))
    return out


def verdict(rows: list[Audited]) -> str:
    """How the signal behaved as the reference set was tightened."""
    flags = [r.signal_present for r in rows]
    if all(flags):
        return "PERSISTS"
    if flags[0] and not flags[-1]:
        return "COLLAPSES"
    if not flags[0]:
        return "absent from the start"
    return "UNSTABLE"
