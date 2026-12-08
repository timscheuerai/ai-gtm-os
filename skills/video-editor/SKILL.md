---
name: video-editor
description: Cut a recorded talk, webinar or walkthrough with ffmpeg from its transcript - trim the start and end, take out false starts, and pull out short clips. Use for "edit this recording", "make clips from this webinar" or YouTube chapters.
---

# Video editor

**Needs:** `ffmpeg`, and a transcript with timestamps. No transcript? Make one with a local Whisper tool, or ask for it.
**Takes:** a recording. **Never overwrite it.**
**Writes:** a cut plan, then the video, the clips and the chapters in `output/`.

## Steps

1. Read the whole transcript before you cut anything.
2. Write the plan as a table and show it:

| From | To | Keep or cut | Why |
|---|---|---|---|
| 0:00 | 0:13 | Cut | False start, the same sentence comes again at 0:13 |

3. After the yes, cut on silences between sentences, never inside a word.
4. Set the loudness to about -14 LUFS.
5. Clips: pick moments that make sense alone, 20 to 60 seconds, with the strongest sentence first. Add captions.
6. Write chapters from the final cut, starting at 0:00.

## Checks

- Watch the first 10 seconds, the last 10 and 2 seconds around every cut. Sound and picture stay together.
- The length matches the plan.
- Nothing said in the clip means something else without its context.

## Afterwards

The transcript goes into `raw/sources/`, so `linkedin-writer` can turn it into posts.

For a designed launch video, use the free [Launch Video Kit](https://github.com/timscheuerai/launch-video-kit).

## Stops

At the plan, and again before anything is uploaded.
