#!/usr/bin/env python3
"""Take customers, open deals, opt-outs and duplicates out of a list before anyone is contacted.

    python3 tools/clean_list.py examples/people.csv --block examples/do-not-contact.csv

Writes output/clean.csv and output/removed.csv, with the reason for every row taken out.

How a block row works, by its reason:
- customer, deal, competitor or partner: the whole company is blocked, also when the row names 1 person.
- opted out, or contacted: that person is blocked. "contacted" with a date ends after 90 days (--days).
- anything else: the person, and the whole company when the domain column is filled in.

Only needs Python 3.9 or newer.
"""
import argparse
import csv
import datetime as dt
import os
import re
import sys

FREE_MAIL = {"gmail.com", "googlemail.com", "outlook.com", "hotmail.com", "live.com", "yahoo.com",
             "icloud.com", "me.com", "proton.me", "protonmail.com", "gmx.net", "gmx.de", "gmx.ch",
             "web.de", "aol.com"}
WHOLE_COMPANY = ("customer", "deal", "competitor", "partner")
ONLY_PERSON = ("opted out", "opt-out", "opt out", "unsubscribed", "contacted")


def cell(row, key):
    return (row.get(key) or "").strip()


def email_of(row):
    return cell(row, "email").lower()


def linkedin_of(row):
    """linkedin.com/in/jane, www.LinkedIn.com/in/jane/?x=1 and the https form are the same person."""
    m = re.search(r"linkedin\.com/in/([^/?#\s]+)", cell(row, "linkedin_url"), re.I)
    return m.group(1).lower() if m else ""


def domain_of(row, from_email=True):
    d = re.sub(r"^https?://", "", cell(row, "domain").lower())
    d = re.sub(r"^www\.", "", d).split("/")[0]
    if not d and from_email and "@" in email_of(row):
        d = email_of(row).split("@")[-1]
    return "" if d in FREE_MAIL else d


def load(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        return list(reader), list(reader.fieldnames or [])


def build_blocks(rows, today, days):
    people, companies = {}, {}
    for i, row in enumerate(rows, 2):
        reason = cell(row, "reason") or "do not contact"
        if reason.lower() == "contacted" and cell(row, "date"):
            try:
                when = dt.date.fromisoformat(cell(row, "date"))
            except ValueError:
                sys.exit(f"Block list row {i}: the date '{cell(row, 'date')}' is not YYYY-MM-DD.")
            if (today - when).days > days:
                continue
            reason = f"contacted on {when}"
        keys = [k for k in (email_of(row), linkedin_of(row)) if k]
        for k in keys:
            people[k] = reason
        word = reason.lower()
        if any(w in word for w in WHOLE_COMPANY):
            company = domain_of(row)
        elif keys and any(w in word for w in ONLY_PERSON):
            company = ""
        else:
            company = domain_of(row, from_email=False)
        if company:
            companies[company] = reason
    return people, companies


def clean(rows, people, companies):
    kept, removed, seen = [], [], set()
    for row in rows:
        ids = [k for k in (linkedin_of(row), email_of(row)) if k]
        why = next((people[k] for k in ids if k in people), None) or companies.get(domain_of(row))
        if not ids:
            why = why or "no email and no LinkedIn URL"
        elif not why and any(k in seen for k in ids):
            why = "duplicate in this list"
        seen.update(ids)
        (removed if why else kept).append({**row, "removed_because": why} if why else row)
    return kept, removed


def save(path, rows, fields):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("list", help="CSV with email, linkedin_url and domain columns")
    p.add_argument("--block", nargs="+", required=True, help="1 or more CSVs of who to leave out")
    p.add_argument("--days", type=int, default=90, help="days before someone may be contacted again (default 90)")
    p.add_argument("--today", type=dt.date.fromisoformat, default=dt.date.today(), help="YYYY-MM-DD, for tests")
    p.add_argument("--out", default="output")
    a = p.parse_args(argv)

    rows, fields = load(a.list)
    if not {"email", "linkedin_url"} & set(fields):
        sys.exit(f"{a.list} needs an email or a linkedin_url column. It has: {', '.join(fields)}")
    blocks = []
    for path in a.block:
        b, names = load(path)
        if not {"email", "linkedin_url", "domain"} & set(names):
            sys.exit(f"{path} needs an email, linkedin_url or domain column. Nothing was cleaned.")
        blocks += b
    kept, removed = clean(rows, *build_blocks(blocks, a.today, a.days))

    os.makedirs(a.out, exist_ok=True)
    save(os.path.join(a.out, "clean.csv"), kept, fields)
    save(os.path.join(a.out, "removed.csv"), removed, fields + ["removed_because"])
    print(f"\n{len(rows)} people in, {len(kept)} safe to contact, {len(removed)} taken out\n")
    for row in removed:
        print(f"  {cell(row, 'name') or email_of(row) or linkedin_of(row) or '?':<22}{row['removed_because']}")
    print(f"\nWritten: {a.out}/clean.csv and {a.out}/removed.csv\n")


if __name__ == "__main__":
    main()
