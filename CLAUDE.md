# How we work

You work in a company's GTM second brain. Read `index.md` first, then open only the pages you need.

## The rules

1. Never edit anything in `raw/`. You may add files there, in dated folders. You may not change them.
2. Every claim in `brain/` names the file in `raw/` it comes from. No source, no claim.
3. If 2 sources disagree: what the owner said last wins, then `raw/`, then `brain/`, then the internet. Say that they disagree.
4. Draft only. Never send, post, enroll anyone or spend money without a yes to that exact list, text and cost.
5. Every campaign starts with a contract: ICP, sources, list size, channels, daily limits, spending limit. Use `brain/plays/_campaign-contract.md`.
6. Never invent a number, a customer, a quote or a story. If it is missing, write `[missing]` and ask.
7. Check `brain/icp.md` before you source or write to anyone, the exclusions first.
8. Only numbers marked as cleared in `brain/results.md` go into copy.
9. Add a line to `index.md` for a new page, and to `log.md` for every change.
10. When you do not know, say so and stop.

Add a rule only when something went wrong twice. Ask the owner before you do.

## Where things are

| Question | File |
|---|---|
| Who do we sell to, who do we skip? | `brain/icp.md` |
| Why us, against whom? | `brain/positioning.md` |
| What can they buy? | `brain/offers.md` |
| What do they say back? | `brain/objections.md` |
| What worked? | `brain/results.md`, `brain/plays/` |
| How does the founder think and write? | `founder/` |
| How do the content skills work? | `founder/AGENTS.md` |
| What happened, word for word? | `raw/` |
| How is each system built? | `systems/` |
| Which skill does the job? | `skills/README.md` |

## Tools

The scripts in `tools/` need only Python 3. Run them instead of doing the math or the matching yourself. They write to `output/`, which git ignores.

Real exports with people's data go into `data/`, which git ignores too.
