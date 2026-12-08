---
name: weekly-review
description: Read the week's numbers per channel, decide what to scale and what to stop, and write what was learned back into the brain. Use every Monday, for "how did last week go" or to close a campaign.
---

# Weekly review

**Reads:** `data/weekly-readout.csv` (columns in `tables/`), `brain/results.md`, the week's new files in `raw/`.
**Writes:** the readout, `brain/results.md`, a play if one won, `log.md`.

## Steps

1. Get the numbers per channel: reached, replied, booked, won. Ask for the ones you can't read. Missing stays missing, it is never 0.
2. Read them in this order: revenue by segment, booked calls, signups. Likes and opens come last.
3. Compare each test cell. With fewer than 100 people in a cell, or fewer than 2 weeks, say it is too early.
4. Put your own rates into the math: `python3 tools/outbound_math.py --meetings <goal> --reply <yours> --book <yours>`.
5. Find the leak: the 1 step that loses the most compared with last month.
6. Read the new calls and replies. New objections and customer words go into the brain, with the source.
7. Suggest **1 thing to scale, 1 thing to stop and 1 test** for the coming week.

## The readout

```text
Week of 2027-01-11

Booked:  9 calls (outbound 4, content 3, signals 2)
Leak:    12 interested replies, 5 without an answer after 1 day
Scale:   UK founders, pain question
Stop:    Funding signal, 0 replies from 140 people
Test:    Same list, resource offer instead of the question
```

The numbers above are made up to show the form.

## Checks

- Every number has a source.
- A play goes into `brain/plays/` only after it brought meetings.

## Stops

At the 3 suggestions. The owner decides.
