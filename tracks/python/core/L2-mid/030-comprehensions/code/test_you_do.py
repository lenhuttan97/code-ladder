import unittest

from you_do import common_tags, index_by_id, long_words


class YouDoTest(unittest.TestCase):
    def test_long_words(self):
        self.assertEqual(long_words("học Python mỗi ngày", 4), ["Python", "ngày"])
        self.assertEqual(long_words("", 4), [])

    def test_index_by_id(self):
        users = [{"id": 7, "name": "Lan"}, {"id": 9, "name": "Minh"}]
        self.assertEqual(index_by_id(users)[9]["name"], "Minh")

    def test_common_tags(self):
        posts = [{"tags": ["sql", "sql"]}, {"tags": ["git", "python"]}, {"tags": ["python"]}]
        self.assertEqual(common_tags(posts), {"python"})


if __name__ == "__main__":
    unittest.main()
