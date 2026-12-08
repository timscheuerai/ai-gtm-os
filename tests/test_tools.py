"""python3 -m unittest discover tests"""
import csv
import datetime as dt
import os
import sys
import tempfile
import unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import clean_list as cl  # noqa: E402
import outbound_math as om  # noqa: E402
import score_signals as ss  # noqa: E402

TODAY = dt.date(2026, 12, 8)
RATES = dict(reply=.01, book=.1, show=.8, close=.25, requests=400, accept=.3, li_reply=.15,
             steps=1, per_inbox=25, per_domain=3)
POINTS = {r["signal"]: (r["kind"], float(r["points"] or 0)) for r in ss.load(ss.POINTS, ["signal", "kind", "points"])}


class Math(unittest.TestCase):
    def test_the_example_in_the_video(self):
        f = om.forward(20000, 1, RATES)
        self.assertEqual([round(f[k]) for k in ("email_replies", "linkedin_replies", "replies", "meetings", "clients")],
                         [200, 18, 218, 22, 4])

    def test_the_table_on_the_map(self):
        for meetings, row in {5: (50, 5000, 250, 10, 15000), 10: (100, 10000, 500, 20, 30000),
                              15: (150, 15000, 750, 30, 45000), 20: (200, 20000, 1000, 40, 60000)}.items():
            b = om.backward(meetings, 0, RATES)
            self.assertEqual((b["replies"], b["people"], b["emails_a_day"], b["inboxes"], b["tam"]), row)
        self.assertEqual(om.backward(15, 0, RATES)["domains"], 10)

    def test_follow_ups_need_more_inboxes_not_more_people(self):
        b = om.backward(15, 0, {**RATES, "steps": 3})
        self.assertEqual((b["people"], b["inboxes"]), (15000, 90))

    def test_linkedin_alone_can_cover_a_small_goal(self):
        self.assertEqual(om.backward(1, 1, RATES)["people"], 0)


class Clean(unittest.TestCase):
    def run_one(self, person, block):
        return cl.clean([person], *cl.build_blocks([block], TODAY, 90))

    def test_a_customer_blocks_every_colleague(self):
        kept, removed = self.run_one({"email": "eva@acme.example"}, {"email": "marta@acme.example", "reason": "existing customer"})
        self.assertEqual((kept, removed[0]["removed_because"]), ([], "existing customer"))

    def test_an_opt_out_blocks_only_that_person(self):
        block = {"email": "marta@acme.example", "domain": "acme.example", "reason": "opted out"}
        self.assertEqual(len(self.run_one({"email": "eva@acme.example"}, block)[0]), 1)
        self.assertEqual(len(self.run_one({"email": "Marta@Acme.example"}, block)[0]), 0)

    def test_a_customer_on_gmail_does_not_block_gmail(self):
        self.assertEqual(len(self.run_one({"email": "x@gmail.com"}, {"email": "y@gmail.com", "reason": "customer"})[0]), 1)

    def test_contacted_ends_after_90_days(self):
        person = {"linkedin_url": "https://www.linkedin.com/in/Jane/?a=1"}
        for date, kept in (("2026-09-09", 0), ("2026-09-08", 1)):
            block = {"linkedin_url": "linkedin.com/in/jane", "reason": "contacted", "date": date}
            self.assertEqual(len(self.run_one(person, block)[0]), kept, date)

    def test_the_example_files(self):
        with tempfile.TemporaryDirectory() as out:
            cl.main([f"{ROOT}/examples/people.csv", "--block", f"{ROOT}/examples/do-not-contact.csv",
                     "--today", "2026-12-08", "--out", out])
            with open(f"{out}/clean.csv", newline="") as f:
                self.assertEqual([r["name"] for r in csv.DictReader(f)], ["Ana Keller", "Dan Reed", "Finn Osei"])


class Signals(unittest.TestCase):
    def tier(self, signals, fit=90):
        rows = [{"domain": "a.example", "company": "A", "signal": s, "date": str(TODAY - dt.timedelta(days=d))} for s, d in signals]
        r = ss.rank(rows, POINTS, {"a.example": fit}, TODAY)[0]
        return r["tier"], r["points"]

    def test_points_fade(self):
        self.assertEqual([self.tier([("champion_joined", d)])[1] for d in (30, 31, 60, 61, 90, 91)], [50, 25, 25, 12.5, 12.5, 0])

    def test_different_signals_add_up_but_repeats_do_not(self):
        self.assertEqual(self.tier([("problem_job_post", 1), ("new_leader", 1)]), ("A", 60))
        self.assertEqual(self.tier([("team_hiring", 1), ("team_hiring", 5)]), ("C", 20))

    def test_fit_comes_first(self):
        self.assertEqual(self.tier([("champion_joined", 1), ("signup", 1)], fit=40)[0], "NO FIT")

    def test_fresh_intent_goes_first(self):
        self.assertEqual(self.tier([("post_engager", 1)])[0], "NOW")
        self.assertEqual(self.tier([("post_engager", 31)])[0], "C")


if __name__ == "__main__":
    unittest.main()
