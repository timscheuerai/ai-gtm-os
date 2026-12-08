# 7. RevOps and attribution

Every touch in 1 CRM, so you see what brings revenue and can do more of it.

[Watch this part](https://www.youtube.com/watch?v=_c1i93uNKuc&t=1302s) · [See it on the map](../map/parts/7-revops.png)

## Sync every touch

| From | What | When |
|---|---|---|
| Outbound | Replies, with campaign and sender | As they come in |
| Content | Engagers, with the post | Every day |
| Signals | The signal and its date | Every day |
| Events | Registered, came or missed it | After the event |
| Calendar | Booked calls, with the owner | As they come in |
| Calls | Transcript, pain, next step, owner | After the call |

## Keep the CRM small

| Company | Person | Deal |
|---|---|---|
| Domain | LinkedIn URL, email | Stage |
| Fit score, tier | Source, campaign | Amount |
| Owner | Last touch | Next step, with a date |

**Stages:** Lead, Interested, Booked call, Won, Lost.

**Every person has 1 source:** cold email, cold LinkedIn, post engager, profile viewer, resource, webinar, website visitor or signup.

**3 things run on their own:**

1. Match on LinkedIn URL, email and domain before a record is created.
2. A positive reply moves the person to Interested, and the company follows.
3. A booked call opens the deal and sets the owner.

## Know where they came from

1. Ask on the form: "Where did you hear about us?" Tracking alone misses a lot.
2. Save the first visit and its UTM tags with the signup.
3. Tag every link you send in a DM:

```text
yoursite.com/?utm_source=linkedin&utm_medium=dm&utm_campaign={play}&utm_content={sender}
```

## Every week, 30 minutes

Run [weekly-review](../skills/weekly-review/SKILL.md). It fills [weekly-readout.csv](../tables/weekly-readout.csv): reached, replied, booked and won, per channel.

Read it in this order: revenue by segment, booked calls, signups. Then decide 1 thing to scale and 1 thing to stop.

What won becomes a file in `brain/plays/`. That closes the loop: the next campaign starts from what worked.

## Done when

- [ ] Every person in the CRM has a source
- [ ] You can say which channel brought last month's calls
- [ ] 1 play was added to the brain
