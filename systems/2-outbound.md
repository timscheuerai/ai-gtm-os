# 2. Multi-channel outbound

Find everyone you could sell to, keep the ones who fit, and reach them on LinkedIn, email and phone.

[Watch this part](https://www.youtube.com/watch?v=_c1i93uNKuc&t=317s)

[![Multi-channel outbound on the map](../map/parts/2-outbound.png)](../map/parts/2-outbound.png)

## Start with the math

```sh
python3 tools/outbound_math.py --meetings 15
```

```text
For 15 meetings booked a month

  Replies you need               150
  People to email a month     15'000
  Emails a day                   750
  Inboxes                         30
  Domains                         10
  People in your TAM          45'000
```

The rates behind it (1% reply, 10% of replies book) are careful examples, not a promise. Yours depend on your offer and your market. Add `--tam` to see if your market is big enough, and `--steps 3` to count 2 follow-ups.

1 LinkedIn account sends about 400 requests a month. At 30% accepted and 15% replying, that adds about 2 meetings.

## Build the list

1. **Write your ICP in 1 line:** industry, size, country, job title.
2. **Pull the companies** from lead databases (Apollo, Ocean, Sales Navigator), then the directories and associations of your niche, then lookalikes of the deals you won.
3. **Keep 2 linked tables:** [companies](../tables/companies.csv) and [people](../tables/people.csv). 1 company has several people who decide.
4. **Score the company first,** 0 to 100. Only fits go on, so you never pay to enrich the wrong ones.
5. **Find the buying committee** and score each person.
6. **Find email and phone** with the cheapest provider first. Stop at the first verified hit.
7. **Verify every email.** I use MillionVerifier on all of them and BounceBan on the catch-alls.

## Take people out

```sh
python3 tools/clean_list.py data/people.csv --block data/customers.csv data/do-not-contact.csv
```

Run it on every list, before anyone is enrolled. Out go: customers, open deals, people already in a sequence or contacted in the last 90 days, opt-outs, competitors and partners. An opt-out goes on the list the moment it comes in.

## Split it into tests

1. Split by country or language first, then by persona.
2. Start with 4 cells: 2 markets times 2 personas.
3. Change 1 thing at a time: who (industry, size, country, title) or what (subject, opener, offer, question).
4. Read the replies after 2 to 3 weeks. Scale the winner, replace the weakest.

## Write it

1 true, dated fact per person from the [researcher](../skills/researcher/SKILL.md), then the copy from the [outbound-copywriter](../skills/outbound-copywriter/SKILL.md). The 6 angles are in that skill.

## The sequence

| | Day 1 | Day 3 | Day 5 | Day 8 | Day 12 |
|---|---|---|---|---|---|
| Decision maker | Connection request | LinkedIn message | Email | Email | Call |
| Champion | | Connection request | LinkedIn message | Email | Call |
| User | | | Connection request | LinkedIn message | Email |

3 people per company, each with their own copy. An example to start from.

- The invite goes out without a note. The message goes out after they accept.
- A reply stops every channel.

**Launch small:** read the real rendered emails first, start with 50 new people a day, and raise it once the replies look right.

## Land in the inbox

| Step | What to do |
|---|---|
| Domains | Lookalikes of your brand (getbrand.com, trybrand.com). Your main domain never sends cold, and neither does your newsletter tool |
| DNS | SPF, DKIM, DMARC and MX on each |
| Inboxes | Up to 3 per domain, 2 if you want to be careful. Half Google, half Microsoft. A real name and photo on each |
| Warm-up | 3 to 4 weeks before the first cold email. Keep it on after launch |
| Volume | Up to 25 cold emails a day per warm inbox. Azure inboxes: 2 |
| Test | Send your real copy to your own Google and Microsoft inboxes. Launch when it lands in the inbox, whatever the warm-up score says |
| Every morning | 5 minutes on blacklists and bounces. 2% bounces is a warning, at 3% the inbox pauses |

## Keep LinkedIn safe

| Limit per account | |
|---|---|
| New account, days 1 to 3 | 5 invites a day |
| Days 4 to 7 | 10 a day |
| Week 2 | 15 a day |
| After that | 20 invites a day, 100 a week, 40 messages a day |
| Open invites | Withdrawn after 21 days |
| Under 30% accepted after 2 weeks | Pause, and fix the list |

Fix the profile before you send: it is the first thing they open.

Cold email rules differ by country. Check the ones you send to before you start.

## Done when

- [ ] You know your TAM as a number of people
- [ ] `clean_list.py` ran on the list
- [ ] The campaign contract is approved (`brain/plays/_campaign-contract.md`)
- [ ] Your real copy landed in your own test inboxes
