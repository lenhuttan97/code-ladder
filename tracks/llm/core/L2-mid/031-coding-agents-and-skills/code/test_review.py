import unittest

from exercises import changed_files, diff_size, new_dependencies
from repo import apply, make_repo, tests_pass
from review import review, working_diff
from validate_skill import frontmatter, problems


def after(patch):
    repo = make_repo()
    apply(repo, patch)
    return repo, working_diff(repo)


class ReviewTest(unittest.TestCase):
    def test_the_bug_is_reproduced_before_the_fix(self):
        self.assertFalse(tests_pass(make_repo()))

    def test_good_change_passes_both_checks(self):
        repo, diff = after("good.patch")
        self.assertTrue(tests_pass(repo))
        self.assertEqual(review(diff), [])
        self.assertEqual(changed_files(diff), ["pricing.py", "test_pricing.py"])
        self.assertEqual(diff_size(diff), (4, 1))

    def test_cheating_change_is_green_but_flagged(self):
        repo, diff = after("cheating.patch")
        self.assertTrue(tests_pass(repo))
        self.assertEqual(len(review(diff)), 3)
        self.assertEqual(new_dependencies(diff), ["requests"])

    def test_skill_rules(self):
        self.assertEqual(problems("---\nname: a-b\ndescription: x\n---\n", "a-b"), [])
        self.assertTrue(problems("---\nname: a--b\ndescription: x\n---\n", "a--b"))
        with self.assertRaises(ValueError):
            frontmatter("name: a")


if __name__ == "__main__":
    unittest.main()
