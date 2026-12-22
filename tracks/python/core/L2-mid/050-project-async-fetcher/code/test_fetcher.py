import asyncio
import unittest

from fake_api import FakeApi
from fetcher import Fetcher


class FetcherTest(unittest.IsolatedAsyncioTestCase):
    async def test_keeps_input_order(self):
        async def call(name):
            await asyncio.sleep(0.03 if name == "slow" else 0)
            return name.upper()

        results = await Fetcher(call).fetch_all(["slow", "fast"])
        self.assertEqual([result.value for result in results], ["SLOW", "FAST"])

    async def test_never_exceeds_the_limit(self):
        api = FakeApi(seconds=0.005)
        await Fetcher(api.get, limit=3).fetch_all([str(n) for n in range(12)])
        self.assertEqual(api.busiest, 3)

    async def test_retries_then_reports(self):
        api = FakeApi(seconds=0, broken={"bad"}, flaky={"flaky"})
        good, flaky, bad = await Fetcher(api.get, retries=2, delay=0).fetch_all(["good", "flaky", "bad"])
        self.assertEqual((good.attempts, flaky.attempts, flaky.value), (1, 2, 5))
        self.assertEqual((bad.attempts, bad.error, bad.value), (3, "ConnectionError", None))
        self.assertEqual(api.calls, 6)

    async def test_timeout(self):
        [result] = await Fetcher(FakeApi(seconds=5).get, timeout=0.01, retries=0).fetch_all(["x"])
        self.assertEqual(result.error, "TimeoutError")

    async def test_bugs_are_not_hidden(self):
        async def buggy(name):
            return name.missing

        with self.assertRaises(AttributeError):
            await Fetcher(buggy).fetch_all(["x"])


if __name__ == "__main__":
    unittest.main()
