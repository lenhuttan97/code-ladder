import threading
import time
import unittest

from measure import run


class GilTest(unittest.TestCase):
    def test_waiting_releases_the_gil(self):
        self.assertLess(run(lambda: time.sleep(0.2), 4), 0.6)

    def test_every_thread_does_its_work(self):
        done = []
        run(lambda: done.append(threading.get_ident()), 4)
        self.assertEqual(len(done), 4)


unittest.main()
