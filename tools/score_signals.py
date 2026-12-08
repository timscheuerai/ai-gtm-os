#!/usr/bin/env python3
"""Rank accounts by their buying signals, so you know who to contact first.

    python3 tools/score_signals.py examples/signals.csv --companies examples/companies.csv

The rules (change the points in tables/signal-points.csv):
- Fit comes first. An account below the fit score is left out, whatever its signals.
- Intent (they came to you) in the last 30 days goes to the top: tier NOW.
- Market signals earn points: full to day 30, half to day 60, a quarter to day 90, then none.
- 2 kinds of market signal add 10 points, 3 or more add 20.
- A from 50 points, B from 30, C below. C waits for the next signal.

Only needs Python 3.9 or newer.
"""
import argparse
import csv
import datetime as dt
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
POINTS = os.path.join(HERE, "..", "tables", "signal-points.csv")
NEXT = {"NOW": "Message them today", "A": "3 buyers: LinkedIn, email, then a call",
        "B": "1 buyer, by email", "C": "Wait for the next signal",
        "REVIEW": "Score the company first", "NO FIT": "Leave out"}
ORDER = list(NEXT)


def load(path, needs):
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        missing = [c for c in needs if c not in (reader.fieldnames or [])]
        if missing:
            sys.exit(f"{path} is missing the column(s): {', '.join(missing)}")
        return [{k: (v or "").strip() for k, v in row.items() if k} for row in reader]


def freshness(age):
    return 1 if age <= 30 else .5 if age <= 60 else .25 if age <= 90 else 0


def rank(signals, points, fit, today, pass_at=70):
    accounts = {}
    for i, s in enumerate(signals, 2):
        if s["signal"] not in points:
            sys.exit(f"Row {i}: '{s['signal']}' is not in tables/signal-points.csv. Known: {', '.join(points)}")
        try:
            age = (today - dt.date.fromisoformat(s["date"])).days
        except ValueError:
            sys.exit(f"Row {i}: the date '{s['date']}' is not YYYY-MM-DD.")
        if age < 0:
            sys.exit(f"Row {i}: the date {s['date']} is in the future.")
        a = accounts.setdefault(s["domain"].lower(), {"company": s["company"], "market": {}, "intent": {}})
        kind, value = points[s["signal"]]
        # the same signal twice counts once, at its freshest
        if kind == "intent":
            if age <= 30:
                a["intent"][s["signal"]] = min(age, a["intent"].get(s["signal"], age))
        elif freshness(age):
            a["market"][s["signal"]] = max(value * freshness(age), a["market"].get(s["signal"], 0))

    out = []
    for domain, a in accounts.items():
        kinds = len(a["market"])
        score = sum(a["market"].values()) + (20 if kinds >= 3 else 10 if kinds == 2 else 0)
        f = fit.get(domain)
        if fit and f is None:
            tier = "REVIEW"
        elif f is not None and f < pass_at:
            tier = "NO FIT"
        else:
            tier = "NOW" if a["intent"] else "A" if score >= 50 else "B" if score >= 30 else "C"
        why = list(a["intent"]) + sorted(a["market"], key=a["market"].get, reverse=True)
        out.append({"tier": tier, "points": round(score, 1), "company": a["company"], "domain": domain,
                    "fit_score": "" if f is None else f"{f:g}", "signals": ", ".join(why) or "older than 90 days",
                    "next_step": NEXT[tier]})
    return sorted(out, key=lambda x: (ORDER.index(x["tier"]), -x["points"], x["company"]))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("signals", help="CSV with domain, company, signal and date columns")
    p.add_argument("--companies", help="CSV with domain and fit_score columns")
    p.add_argument("--points", default=POINTS)
    p.add_argument("--pass-at", type=float, default=70, help="lowest fit score that counts as a fit (default 70)")
    p.add_argument("--today", type=dt.date.fromisoformat, default=dt.date.today(), help="YYYY-MM-DD, for tests")
    p.add_argument("--out", default="output")
    a = p.parse_args(argv)

    points = {r["signal"]: (r["kind"], float(r["points"] or 0)) for r in load(a.points, ["signal", "kind", "points"])}
    fit = {}
    if a.companies:
        for r in load(a.companies, ["domain", "fit_score"]):
            if r["fit_score"]:
                try:
                    fit[r["domain"].lower()] = float(r["fit_score"])
                except ValueError:
                    sys.exit(f"{r['domain']}: the fit score '{r['fit_score']}' is not a number.")
        if not fit:
            sys.exit(f"{a.companies} has no fit scores yet. Score the companies first.")
    rows = rank(load(a.signals, ["domain", "company", "signal", "date"]), points, fit, a.today, a.pass_at)
    if not rows:
        sys.exit("No signals in that file.")

    os.makedirs(a.out, exist_ok=True)
    path = os.path.join(a.out, "ranked-accounts.csv")
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"\n{'Tier':<8}{'Points':>6}  {'Company':<20}{'Next step':<42}Signals")
    for r in rows:
        print(f"{r['tier']:<8}{r['points']:>6g}  {r['company']:<20}{r['next_step']:<42}{r['signals']}")
    if not a.companies:
        print("\nNo company scores given, so fit was not checked. Add --companies.")
    print(f"\nWritten: {path}\n")


if __name__ == "__main__":
    main()
