# AI GTM OS

**The 7 systems I use to get B2B SaaS customers, as a repo your coding agent can run.**

Your ICP, your offers, your customer calls and your voice live in 1 folder. Claude Code or Codex reads it and does the work: it sources lists, ranks signals, writes the outbound and the posts, and drafts the replies. You approve.

[Use this template](https://github.com/new?template_name=ai-gtm-os&template_owner=timscheuerai&visibility=private) · [Download ZIP](https://github.com/timscheuerai/ai-gtm-os/archive/refs/heads/main.zip) · [Watch the 23-minute walkthrough](https://youtu.be/_c1i93uNKuc)

[![The 7 systems on 1 map](map/ai-gtm-os-map-preview.png)](map/ai-gtm-os-map.png)

[Open the map as an image](map/ai-gtm-os-map.png) or [edit it in Excalidraw](map/README.md).

## Start here

1. Click [Use this template](https://github.com/new?template_name=ai-gtm-os&template_owner=timscheuerai&visibility=private). **Keep your copy private**, your customer calls go in there.
2. Clone it and open the folder in Claude Code or Codex.
3. Paste this:

```text
Read CLAUDE.md and use the setup-brain skill. Set this repo up for my company.
Ask me 1 question at a time. Don't invent anything, and don't send anything.
```

Plan about 90 minutes. At the end, open a new chat and ask: "Who do we sell to, and who do we refuse?" If it answers from your files, it works.

## The 7 systems

| | System | What you get | Video |
|---|---|---|---|
| 1 | [GTM Second Brain](systems/1-second-brain.md) | Agents that know who you sell to and how you talk | [0:59](https://www.youtube.com/watch?v=_c1i93uNKuc&t=59s) |
| 2 | [Multi-channel outbound](systems/2-outbound.md) | The math, the list, the copy, the sequence, the inboxes | [5:17](https://www.youtube.com/watch?v=_c1i93uNKuc&t=317s) |
| 3 | [Signal-based plays](systems/3-signals.md) | A ranked list of who to contact today | [14:12](https://www.youtube.com/watch?v=_c1i93uNKuc&t=852s) |
| 4 | [Founder-led and employee-led content](systems/4-content.md) | 4 posts a week from 1 interview, and DMs to the engagers who fit | [15:50](https://www.youtube.com/watch?v=_c1i93uNKuc&t=950s) |
| 5 | [Events and webinars](systems/5-events.md) | The messages before, on the day and after | [19:24](https://www.youtube.com/watch?v=_c1i93uNKuc&t=1164s) |
| 6 | [Conversion](systems/6-conversion.md) | What to answer to every kind of reply | [21:04](https://www.youtube.com/watch?v=_c1i93uNKuc&t=1264s) |
| 7 | [RevOps and attribution](systems/7-revops.md) | What brings revenue, written back into the brain | [21:42](https://www.youtube.com/watch?v=_c1i93uNKuc&t=1302s) |

Don't build all 7 at once. Build system 1, then 1 of 2 to 5, then run it through 6 and 7.

## Try it in 1 minute

Only needs Python 3. No account, no API key, nothing is sent.

```sh
# How many emails, inboxes and domains for 15 meetings a month?
python3 tools/outbound_math.py --meetings 15

# Who should I contact first?
python3 tools/score_signals.py examples/signals.csv --companies examples/companies.csv --today 2026-12-08

# Who must not be on my list?
python3 tools/clean_list.py examples/people.csv --block examples/do-not-contact.csv --today 2026-12-08
```

The companies and people in `examples/` are made up. The rates in the math are careful examples. Put in your own after 2 to 3 weeks of sending.

## What is in the repo

```text
CLAUDE.md     10 rules every agent follows
brain/        ICP, positioning, offers, objections, results, plays
founder/      the person who posts, and the rules for content
raw/          your calls, campaigns and sources, never edited
systems/      how to build each of the 7, step by step
skills/       91 skills: 12 core, and a library of 79
tables/       empty tables for your CRM or spreadsheet
tools/        outbound math, signal ranking, list cleaning, skill check
map/          the whole system in Excalidraw
```

[All 91 skills](skills/README.md) stop for your approval before anything is sent, posted or paid for. Start with the 12 core skills; the library adds depth for content, video and OXYGEN.

## What you still need

This repo is the brain and the playbook. To find emails, send and sync, you connect your own tools. I run it on [OXYGEN](https://oxygen-agent.com/?utm_source=github&utm_campaign=ai-gtm-os), the GTM platform I'm building, but every step works with other tools too. The 28 skills in the [OXYGEN group](skills/README.md#oxygen) need an OXYGEN account.

## Want it installed with you?

I install this system at B2B tech companies. [Book a GTM strategy call](https://saas-os.com/?utm_source=github&utm_campaign=ai-gtm-os).

---

Built by [Tim Scheuer](https://www.linkedin.com/in/tim-scheuer-91b005237/). [MIT license](LICENSE): use it, change it, sell with it.
