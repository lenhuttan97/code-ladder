import unittest

from you_do import Playlist, evens, first, flatten


class YouDoTest(unittest.TestCase):
    def test_evens_never_ends(self):
        self.assertEqual(first(4, evens()), [0, 2, 4, 6])

    def test_flatten(self):
        self.assertEqual(list(flatten([1, [2, [3, []]], 4])), [1, 2, 3, 4])

    def test_playlist_can_be_repeated(self):
        playlist = Playlist(["a", "b"])
        self.assertEqual(list(playlist), ["a", "b"])
        self.assertEqual(list(playlist), ["a", "b"])


if __name__ == "__main__":
    unittest.main()
