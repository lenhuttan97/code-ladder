import asyncio
import time
import unittest

from you_do import retry, run_blocking, with_default


class YouDoTest(unittest.IsolatedAsyncioTestCase):
    async def test_with_default(self):
        self.assertEqual(await with_default(asyncio.sleep(0, "fast"), 1, "late"), "fast")
        self.assertEqual(await with_default(asyncio.sleep(5, "slow"), 0.01, "late"), "late")

    async def test_retry(self):
        calls = 0

        async def flaky():
            nonlocal calls
            calls += 1
            if calls < 3:
                raise ConnectionError
            return "ok"

        self.assertEqual(await retry(flaky, times=3), "ok")
        calls = -10
        with self.assertRaises(ConnectionError):
            await retry(flaky, times=2)

    async def test_blocking_calls_overlap(self):
        start = time.perf_counter()
        await asyncio.gather(*(run_blocking(time.sleep, 0.1) for _ in range(3)))
        self.assertLess(time.perf_counter() - start, 0.25)


if __name__ == "__main__":
    unittest.main()
