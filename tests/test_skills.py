"""python3 -m unittest discover tests"""
import os
import sys
import unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import check_skills  # noqa: E402


class Skills(unittest.TestCase):
    def test_every_skill_and_every_path_it_names(self):
        names, problems = check_skills.check()
        self.assertEqual(problems, [])
        self.assertEqual(len(names), 91)


if __name__ == "__main__":
    unittest.main()
