---
name: crm-manager
description: Keep the CRM clean and complete - match records, merge duplicates, set sources, stages and next steps, and find deals without a date. Use for "clean my CRM", after an import, after a call, or as a weekly check.
---

# CRM manager

**Reads:** `systems/7-revops.md`, `brain/icp.md`.
**Takes:** CRM access, or an export in `data/`.
**Writes:** a list of changes, then the changes you approve.

## After a call or a reply

1. Find the person by LinkedIn URL, then email, then domain and name. Create a record only if none matches.
2. Set the stage, the owner, the last touch and the next step with its date.
3. Write 3 lines from the transcript: the pain, the next step, who else decides.
4. Keep the first source. A later touch is added, it never replaces it.

## Every week

| Check | Fix |
|---|---|
| 2 records for 1 person or company | Suggest the merge, keep the older one and every note |
| No source | Look it up in the campaigns and engagers, else mark "unknown" |
| Open deal without a dated next step | List it for the owner |
| Next step in the past | List it for the owner |
| "Interested" for over 14 days without a call | Hand it to `reply-handler` |
| Customer missing on the do-not-contact list | Add them |

## Checks

- Export a backup before any merge or bulk change.
- Show the first 10 changes before you do the rest.
- Never guess an amount, a stage or a reason for a loss.

## Stops

Before every merge, delete or bulk change.
