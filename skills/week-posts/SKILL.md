---
name: week-posts
description: Plan and draft a week of content using the author's configured pillars, source material, voice, cadence and optional Notion board. Uses the pillars, funnel and an optional Notion board. For 4 posts from 1 interview transcript, use linkedin-writer.
---

Workspace: paths below resolve from the repo root. The author's context is in `founder/` and `brain/`, sources in `raw/`, working files in `output/`. Read the root `CLAUDE.md` and `founder/AGENTS.md`. Skill-local `references/` and flowchart `scripts/` resolve from this skill directory.


# Plan the week

Read `AGENTS.md`, `index.md`, the relevant identity and audience pages, `brain/results.md`, founder/goals.md, founder/content-pillars.md, founder/funnel.md and founder/voice-examples.md. Read local preferences if present. When the context also holds the author's verbatim words, a story bank or a page on what performs on their account, read those too; personal stories come only from material marked public or approved by the author.

## Choose the dates and material

Use the requested dates, time zone, platform and cadence. Do not inherit a particular founder's weekdays or a fixed four-post schedule. If the user wants a dated plan and the time zone or cadence is unknown, ask for those choices together. An undated draft batch can proceed without them.

Read the configured Notion taxonomy, topic page-body subtopics, recent published content and future cards when available. Otherwise use the local strategy and supplied history. Do not claim recent topics are unused when history is inaccessible.

Select distinct source-backed angles and an appropriate pillar mix. One per pillar is a useful option, not a mandate. Avoid repeating a recent idea unless the new post has a clear new contribution. Pick one pillar, topic, subtopic and funnel job for each piece. Do not silently create a new taxonomy to fill a slot.

If key material is missing, complete the supported part of the plan and identify the source needed for the rest. Do not fabricate posts to hit a count.

## Draft and save

Use the local `linkedin-copywriter` skill for LinkedIn pieces. Other platforms use the configured format and voice rules. Keep proof and conversion targets grounded.

A request to draft a week into the board authorizes creating draft cards in the configured board. Follow `founder/notion-schema.md`; query existing dates and titles first. Use Status = Creating, one Pillar value, Platform, planned Publish date and one paste-ready text code block in each card. After an ambiguous result, query before retrying.

Without Notion, return the plan and drafts in chat. Do not start a local posts database or pretend cards were saved.

Report date, pillar, topic, funnel job and card link where created. State which content is still waiting on input. Log the run without duplicating post copy. A planned date is not a scheduled publishing action.

## Newest method (2026-11 refresh)

- Read the author's newest stances and never-say list before proposing; numbers come only from the cleared proof page.
- Read the pillar page of each slot before filling it.
- Include experience-led candidates when the week's real material supports them: show the situation, the stakes, the author's actual decision or reaction, and what is known or unresolved before moving to the lesson. A single incident can carry a whole post. Keep systems and framework posts too; never invent vulnerability, dialogue or results to fill a slot.
- Run every draft through `founder/slop-filter.md`.
