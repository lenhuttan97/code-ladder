import random
import unittest
from collections import Counter

from solutions import Twitter, find_kth_largest, k_closest, least_interval, merge_sorted


class SolutionsTest(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(11)

    def test_k_closest(self):
        for _ in range(200):
            points = [[self.rng.randint(-5, 5), self.rng.randint(-5, 5)] for _ in range(self.rng.randint(1, 8))]
            k = self.rng.randint(1, len(points))
            distance = lambda p: p[0] ** 2 + p[1] ** 2
            self.assertEqual(sorted(map(distance, k_closest(points, k))), sorted(map(distance, points))[:k])

    def test_kth_largest(self):
        for _ in range(200):
            nums = [self.rng.randint(-5, 5) for _ in range(self.rng.randint(1, 9))]
            k = self.rng.randint(1, len(nums))
            self.assertEqual(find_kth_largest(nums, k), sorted(nums)[-k])

    def test_least_interval_matches_formula(self):
        for _ in range(300):
            tasks = [self.rng.choice("ABCD") for _ in range(self.rng.randint(1, 12))]
            cooldown = self.rng.randint(0, 4)
            amounts = Counter(tasks).values()
            top = max(amounts)
            formula = (top - 1) * (cooldown + 1) + sum(a == top for a in amounts)
            self.assertEqual(least_interval(tasks, cooldown), max(len(tasks), formula))

    def test_twitter_matches_brute_force(self):
        twitter, log, following = Twitter(), [], set()
        for tweet_id in range(1000):
            a, b = self.rng.randint(1, 4), self.rng.randint(1, 4)
            action = self.rng.choice(["post", "follow", "unfollow", "feed"])
            if action == "post":
                twitter.post_tweet(a, tweet_id)
                log.append((a, tweet_id))
            elif action == "follow":
                twitter.follow(a, b)
                following.add((a, b))
            elif action == "unfollow":
                twitter.unfollow(a, b)
                following.discard((a, b))
            else:
                brute = [t for author, t in reversed(log) if author == a or (a, author) in following][:10]
                self.assertEqual(twitter.get_news_feed(a), brute)

    def test_merge_sorted(self):
        for _ in range(200):
            lists = [sorted(self.rng.randint(0, 9) for _ in range(self.rng.randint(0, 4))) for _ in range(4)]
            self.assertEqual(merge_sorted(lists), sorted(sum(lists, [])))


if __name__ == "__main__":
    unittest.main()
