---
name: signal-scraper
description: Collect buying signals into 1 table, rank the accounts and say who to contact today. Use for "who should I contact today", a daily signal run, or to set up signal tracking.
---

# Signal scraper

**Reads:** `brain/icp.md`, `tables/signal-points.csv`.
**Takes:** exports or tool access for the signals you track.
**Writes:** `data/signals.csv`, `output/ranked-accounts.csv`, and today's short list.

## Steps

1. On the first run, pick 2 or 3 signals with the owner. Take the ones they can read every day. Intent (signups, engagers, resource requests) before market signals.
2. Add each new signal as 1 row: domain, company, person, signal, date, source. Use the names in `signal-points.csv`. The date is when it happened, not when you found it.
3. Run `python3 tools/score_signals.py data/signals.csv --companies data/companies.csv`.
4. Companies marked REVIEW have no fit score yet. Score them with `icp.md` and run it again.
5. Hand over tiers NOW and A: who, which signal, how old, and the 1 thing worth writing about.

## Today's list

```text
NOW  Dunewell, Dan Reed, founder. Commented on Monday's post about warm-up, 1 day ago.
A    Alderpay, Ana Keller, head of sales. Job post about outbound, 7 days ago. New leader, 18 days ago.
```

## Checks

- Every signal has a date and a source you can open.
- Nobody is contacted on 1 weak signal.
- Customers and open deals are out (`tools/clean_list.py`).
- Collect only what the platform's rules and your local privacy law allow.

## Every 30 days

Compare the meetings per signal in `brain/results.md` with the points. Suggest new points, with the numbers behind them.

## Stops

At the list. Writing and sending are separate steps.
