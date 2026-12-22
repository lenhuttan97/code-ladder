# module used by demo.py and the tests
"""A pretend network: every call waits, some calls fail, and it counts the traffic."""
import asyncio


class FakeApi:
    def __init__(self, seconds=0.1, broken=(), flaky=()):
        self._seconds = seconds
        self._broken = set(broken)
        self._fails_once = set(flaky)
        self.active = self.busiest = self.calls = 0

    async def get(self, name):
        self.calls += 1
        self.active += 1
        self.busiest = max(self.busiest, self.active)
        try:
            await asyncio.sleep(self._seconds)
            if name in self._broken:
                raise ConnectionError(name)
            if name in self._fails_once:
                self._fails_once.remove(name)
                raise ConnectionError(name)
            return len(name)
        finally:
            self.active -= 1
