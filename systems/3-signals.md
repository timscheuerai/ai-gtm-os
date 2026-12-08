# 3. Signal-based plays

Outbound gives you volume. Signals tell you who to contact first. They reply more, but there are fewer of them, so run both.

[Watch this part](https://www.youtube.com/watch?v=_c1i93uNKuc&t=852s)

[![Signal-based plays on the map](../map/parts/3-signals.png)](../map/parts/3-signals.png)

## Track these

| Intent: they came to you | Market: something changed at the account |
|---|---|
| Signup | Job change: a past champion or a new leader |
| Resource request | Job post about the problem you solve |
| Post engager | Funding |
| New follower | Headcount growth in the team you sell to |
| Profile viewer | Follows a competitor |
| Website visitor | Engages with the topic, under the creators your buyers read |

Intent goes first. Everyone can buy the market signals, so they show you who might be looking, and give you no edge on their own.

Start with 2 or 3 you can read every day. Each one is 1 row in [signals.csv](../tables/signals.csv).

## Rank them

```sh
python3 tools/score_signals.py examples/signals.csv --companies examples/companies.csv --today 2026-12-08
```

```text
Tier    Points  Company             Next step                                 Signals
NOW          0  Dunewell            Message them today                        post_engager
A           60  Alderpay            3 buyers: LinkedIn, email, then a call    problem_job_post, new_leader
B           35  Brightdesk          1 buyer, by email                         team_hiring, follows_competitor
C         12.5  Cobaltly            Wait for the next signal                  hiring_leader
REVIEW      20  Fernlane            Score the company first                   team_hiring
NO FIT      50  Everforma           Leave out                                 champion_joined
```

- **Fit comes first.** A strong signal never rescues a bad fit.
- **Signals fade.** Full points to day 30, half to day 60, a quarter to day 90, then none.
- **They add up.** 2 kinds of signal add 10 points, 3 or more add 20.
- **1 weak signal alone never starts outreach.**

The points in [signal-points.csv](../tables/signal-points.csv) are a starting point. After 30 days, reset them from the meetings each signal really brought. To track funding or headcount, add a row with your own points.

## Write about the moment

```text
{what is happening at their company}
{the problem it usually brings}
{a resource that helps, offered as a question}
```

| Signal | What you write |
|---|---|
| Comment | Pick up what they wrote, ask about the problem |
| Job post | Write about the work the hire should fix |
| Profile view | Never mention it. Ask about their work |

25 to 45 words. The moment is your reason to write, so skip the "saw that you" opener. No real reference, no message.

## Done when

- [ ] 2 or 3 signals arrive in 1 table every day
- [ ] The ranked list is read every morning
- [ ] Someone who engaged this morning gets a message today
