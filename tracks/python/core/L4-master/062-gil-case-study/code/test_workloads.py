import unittest

from workloads import call_api, call_api_async, event_loop, one_by_one, processes, threads


class WorkloadTest(unittest.TestCase):
    def test_every_runner_keeps_the_order_of_results(self):
        expected = one_by_one(call_api)
        self.assertEqual(threads(call_api), expected)
        self.assertEqual(processes(call_api), expected)
        self.assertEqual(event_loop(call_api_async), expected)


if __name__ == "__main__":
    unittest.main()
