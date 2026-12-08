#!/usr/bin/env python3
"""How much outbound you need for the meetings you want.

    python3 tools/outbound_math.py --meetings 15
    python3 tools/outbound_math.py --meetings 15 --tam 20000 --reply 2
    python3 tools/outbound_math.py --people 20000 --linkedin-accounts 1

The default rates are conservative examples. After 2 to 3 weeks, put in your own.
Only needs Python 3.9 or newer.
"""
import argparse
import math

WORKING_DAYS = 20      # a month
MONTHS_PER_CYCLE = 3   # nobody is emailed twice in 90 days


def up(x):
    """Round up, without 15.000000001 becoming 16."""
    return math.ceil(round(x, 6))


def n(x):
    return f"{int(x):,}".replace(",", "'")


def linkedin_replies(accounts, r):
    return accounts * r["requests"] * r["accept"] * r["li_reply"]


def forward(people, accounts, r):
    """From people reached to new clients, for 1 month."""
    email = people * r["reply"]
    linkedin = linkedin_replies(accounts, r)
    replies = email + linkedin
    meetings = replies * r["book"]
    return {"email_replies": email, "linkedin_replies": linkedin, "replies": replies,
            "meetings": meetings, "held": meetings * r["show"],
            "clients": meetings * r["show"] * r["close"]}


def backward(meetings, accounts, r):
    """From the meetings you want to the people, inboxes and domains, for 1 month."""
    replies = meetings / r["book"]
    from_email = max(0.0, replies - linkedin_replies(accounts, r))
    people = up(from_email / r["reply"])
    per_day = up(people * r["steps"] / WORKING_DAYS)
    inboxes = up(per_day / r["per_inbox"])
    return {"replies": up(replies), "people": people, "emails_a_day": per_day,
            "inboxes": inboxes, "domains": up(inboxes / r["per_domain"]),
            "tam": people * MONTHS_PER_CYCLE}


def check_tam(tam, plan, meetings, accounts, r):
    """Does the market hold enough people for the goal?"""
    if plan["tam"] <= tam:
        return f"Your TAM of {n(tam)} people is big enough. The plan uses {n(plan['tam'])} of them in 90 days."
    possible = forward(tam / MONTHS_PER_CYCLE, accounts, r)["meetings"]
    from_email = max(0.0, meetings / r["book"] - linkedin_replies(accounts, r))
    needed = from_email / (tam / MONTHS_PER_CYCLE) * 100
    return (f"Your TAM of {n(tam)} people is too small for {meetings:g} meetings a month at these rates.\n"
            f"It holds about {possible:.0f} a month. For {meetings:g} you need a reply rate of {needed:.1f}%, "
            "or more LinkedIn accounts.")


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    goal = p.add_mutually_exclusive_group(required=True)
    goal.add_argument("--meetings", type=float, help="meetings you want booked a month")
    goal.add_argument("--people", type=float, help="people you email a month")
    p.add_argument("--linkedin-accounts", type=int, default=0)
    p.add_argument("--tam", type=int, help="people in your market with a usable email")
    p.add_argument("--reply", type=float, default=1, help="email reply rate in %% (default 1)")
    p.add_argument("--book", type=float, default=10, help="replies that book in %% (default 10)")
    p.add_argument("--show", type=float, default=80, help="show-up rate in %% (default 80)")
    p.add_argument("--close", type=float, default=25, help="close rate in %% (default 25)")
    p.add_argument("--requests", type=float, default=400, help="LinkedIn requests a month per account (default 400)")
    p.add_argument("--accept", type=float, default=30, help="LinkedIn acceptance rate in %% (default 30)")
    p.add_argument("--li-reply", type=float, default=15, help="LinkedIn reply rate in %% (default 15)")
    p.add_argument("--steps", type=float, default=1, help="emails per person, follow-ups included (default 1)")
    p.add_argument("--per-inbox", type=float, default=25, help="cold emails a day per warm inbox (default 25)")
    p.add_argument("--per-domain", type=float, default=3, help="inboxes per domain (default 3)")
    a = p.parse_args(argv)

    r = {k: getattr(a, k) / 100 for k in ("reply", "book", "show", "close", "accept", "li_reply")}
    r.update(requests=a.requests, steps=a.steps, per_inbox=a.per_inbox, per_domain=a.per_domain)
    if not all(0 < r[k] <= 1 for k in ("reply", "book", "show", "close", "accept", "li_reply")):
        p.error("rates are percentages above 0 and up to 100")
    if min(a.requests, a.steps, a.per_inbox, a.per_domain) <= 0 or a.linkedin_accounts < 0:
        p.error("volumes must be above 0")
    if (a.meetings if a.meetings is not None else a.people) <= 0 or (a.tam is not None and a.tam <= 0):
        p.error("the goal and the TAM must be above 0")

    if a.people is not None:
        f = forward(a.people, a.linkedin_accounts, r)
        print(f"\n1 month: {n(a.people)} people emailed, {a.linkedin_accounts} LinkedIn account(s)\n")
        print(f"  Replies from email      {f['email_replies']:>8.0f}")
        print(f"  Replies from LinkedIn   {f['linkedin_replies']:>8.0f}")
        print(f"  Replies in total        {f['replies']:>8.0f}")
        print(f"  Meetings booked         {f['meetings']:>8.0f}")
        print(f"  Meetings held           {f['held']:>8.0f}")
        print(f"  New clients             {f['clients']:>8.0f}\n")
        return

    b = backward(a.meetings, a.linkedin_accounts, r)
    print(f"\nFor {a.meetings:g} meetings booked a month\n")
    for label, key in (("Replies you need", "replies"), ("People to email a month", "people"),
                       ("Emails a day", "emails_a_day"), ("Inboxes", "inboxes"),
                       ("Domains", "domains"), ("People in your TAM", "tam")):
        print(f"  {label:<26}{n(b[key]):>8}")
    print()
    if a.tam:
        print(check_tam(a.tam, b, a.meetings, a.linkedin_accounts, r) + "\n")
    if a.steps == 1:
        print("This counts 1 email per person. With 2 follow-ups, add --steps 3.\n")


if __name__ == "__main__":
    main()
