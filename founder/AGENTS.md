# Content rules

The rules for the content skills in the [skill library](../skills/README.md): posts, newsletters, articles, videos, graphics and engagement. Every rule in [CLAUDE.md](../CLAUDE.md) applies first.

## Where things live

| What | File |
|---|---|
| The person who posts: story, beliefs, ideal follower, voice, ideas | the 7 files in `founder/` |
| Positioning and the numbers cleared for copy | `brain/positioning.md`, `brain/results.md` |
| Content pillars | `founder/content-pillars.md` |
| Funnel, goals | `founder/funnel.md`, `founder/goals.md` |
| Copy checklist and formats | `founder/slop-filter.md`, `founder/formats.md` |
| Creators to learn from | `founder/creator-bank.md` |
| Visual identity | `brain/brand.md`, made by the graphic-designer skill the first time it runs |
| Notion mapping, if you use Notion | `founder/notion-schema.md` |
| Interview and source templates | `founder/templates/` |
| Sources, word for word | `raw/` |
| Temporary research | `research/`, which git ignores |
| Working exports | `output/`, which git ignores |

## Empty means unknown

A page with `[ ]` or an empty table holds prompts, not facts. Don't invent a story, an opinion, an audience, a number, an offer, a voice or a visual identity. Fill it from what the owner supplied. A creator in `founder/creator-bank.md` can teach a technique. It doesn't tell you what the owner lived or believes.

Keep apart what the owner said, what a source shows and what you think it means. Note the date and whether it may be used in public. If that is unclear, it stays out of public copy.

## Read, then write

Start at `index.md`. Search with `rg`, or with `tools/qmd.sh` if qmd is installed. Read the whole source behind a claim. Before you draft, read the founder files, `brain/positioning.md` and the cleared numbers in `brain/results.md`.

## Connections and drafts

Local settings go in `founder/workspace.local.json` and `founder/notion.local.json`, which git ignores. Start from the example files next to them. They hold names, preferences and IDs, never passwords or keys.

If Notion is connected, read the configured page and databases before you write. Never guess a destination from another repo or account. Without Notion, return drafts in the chat. Don't create a second posts database.

## Visual work

Start at `brain/brand.md`. No colours, fonts, logo or footer are approved until the owner says so. If a graphic is needed before the brand page exists, make a plain draft and say so. Deliver the editable source and look at the rendered file.

## What a draft allows

A draft doesn't allow publishing, scheduling or outreach. Capturing context doesn't allow paid enrichment. Ask for each.

Adapted from the context rules of the [GTM Architecture kit](https://github.com/timscheuerai/gtm-architecture-template/blob/main/context/AGENTS.md).
