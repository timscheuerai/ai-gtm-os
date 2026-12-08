# 1. GTM Second Brain

Everything your agents need to know about your company, in 1 GitHub repo. The other 6 systems read from it and write back to it.

[Watch this part](https://www.youtube.com/watch?v=_c1i93uNKuc&t=59s) · [See it on the map](../map/parts/1-second-brain.png)

## Set it up

1. Make your own **private** copy of this repo.
2. Put 3 real things into `raw/`: your last 5 call transcripts, your last campaign with the replies, your website copy.
3. Run the [setup-brain](../skills/setup-brain/SKILL.md) skill. It interviews you 1 question at a time and drafts the pages in `brain/` and `founder/`.
4. Read every page and correct it. The first ICP draft is usually right in most places and wrong in 2 important ones. Only you can find those.
5. Open a new chat and ask: "Who do we sell to, and who do we refuse?" If the answer comes from your files, it works. If it guesses, fix `icp.md`.

## What is in it

| Folder | What | Who writes it |
|---|---|---|
| `raw/` | Calls, campaigns, sources | You add, nobody edits |
| `brain/` | ICP, positioning, offers, objections, results, plays | The agent writes, you correct |
| `founder/` | 7 files about the person who posts | You, with the agent asking |
| `CLAUDE.md` | The rules | Only you |
| `index.md`, `log.md` | What exists, what changed | The agent |

## Keep it alive

- Every call, reply and post goes back into `raw/`. That is how the agents get better.
- When the folder gets big, add a search tool so the agent finds pages by words and by meaning.
- Open the folder in Obsidian if you want to see the pages as a graph.

## Done when

- [ ] A new chat answers who you sell to, and who not, from your files
- [ ] Every claim in `brain/` names its source
- [ ] `voice-examples.md` holds at least 5 things you wrote yourself
