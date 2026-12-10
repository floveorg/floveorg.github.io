#!/usr/bin/env python3
"""
Artefacto de escala para el banco de lifespans.
Uso:
  python3 scale_artifact.py            # resumen por categoría
  python3 scale_artifact.py 2.3e9 7.9e13  # un par (s, l)
"""
import csv, math, sys, os
from collections import defaultdict

CSV = os.path.join(os.path.dirname(__file__), "LIFESPANS_BANK_REAL.csv")


def c_obs(s, l):
    return 2 * min(s, l) / (s + l)


def r_dec(s, l):
    return abs(math.log10(l) - math.log10(s))


def artifact(s, l):
    r = r_dec(s, l)
    return r / (1 + r)


def c_bio(s, l):
    return c_obs(s, l) * (1 + r_dec(s, l))


def pair(s, l):
    print(f"s={s:.3e}  l={l:.3e}")
    print(f"R={r_dec(s,l):.2f} dec   C_obs={c_obs(s,l):.3e}   A={artifact(s,l):.3f}   C_bio={c_bio(s,l):.3e}")


def summary():
    rows = list(csv.DictReader(open(CSV, encoding="utf-8")))
    groups = defaultdict(list)
    for r in rows:
        groups[r["category"]].append(float(r["seconds"]))
    print(f"{'categoría':14} {'n':>4} {'min_s':>11} {'max_s':>11} {'R':>6} {'C_obs':>11} {'A':>6} {'C_bio':>11}")
    for cat, v in groups.items():
        mn, mx = min(v), max(v)
        print(f"{cat:14} {len(v):4d} {mn:11.3e} {mx:11.3e} {r_dec(mn,mx):6.2f} "
              f"{c_obs(mn,mx):11.3e} {artifact(mn,mx):6.3f} {c_bio(mn,mx):11.3e}")


if __name__ == "__main__":
    if len(sys.argv) == 3:
        pair(float(sys.argv[1]), float(sys.argv[2]))
    else:
        summary()
