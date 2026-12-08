---
name: lead-sourcer
description: Turn the ICP into a counted, scored and cleaned list of companies and people. Use for "build me a list", "how big is our market", "find companies like", or at the start of a campaign.
---

# Lead sourcer

**Reads:** `brain/icp.md`, `brain/results.md`.
**Takes:** a segment in 1 line, and a spending limit.
**Writes:** `data/companies.csv` and `data/people.csv`, with the columns in `tables/`.

## Steps

1. Fill `brain/plays/_campaign-contract.md` with the owner. No contract, no list.
2. **Count before you buy.** Use free previews and search counts: how many companies, how many people each. Then run `python3 tools/outbound_math.py --meetings <goal> --tam <people>` and say plainly if the market is too small for the goal.
3. Pull the companies: databases first, then the directories and associations of the niche, then lookalikes of won deals. Write the source on every row.
4. Dedupe on the domain. Score each company with `icp.md`, and write the reason next to the score. Missing facts mean "review", never a guess.
5. Only for companies that pass: find the decision maker, the champion and the user. Score each person.
6. Run `python3 tools/clean_list.py data/people.csv --block <customers, open deals, do-not-contact>`. Ask for the customer list if you don't have it. Don't skip this step.
7. Only for who is left: find the email, cheapest provider first, stop at the first verified hit. Verify every one.

## Checks

- Open 10 random rows by hand. If 2 or more are wrong, fix the source or the score before you go on.
- Nobody on the list is a customer.
- The cost stays under the limit in the contract.

## Stops

Before every paid step, with the number of rows and the price. Then before anyone is enrolled.
