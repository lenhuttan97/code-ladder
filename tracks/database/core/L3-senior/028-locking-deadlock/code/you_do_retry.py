"""Run a transaction again when it lost a lock conflict."""
import random
import sqlite3
import time


def with_retry(work, attempts=4, base_delay=0.01, sleep=time.sleep):
    """work() must run one whole transaction and roll it back on error."""
    for attempt in range(1, attempts + 1):
        try:
            return work()
        except sqlite3.OperationalError as error:
            busy = error.sqlite_errorcode & 0xFF == sqlite3.SQLITE_BUSY
            if not busy or attempt == attempts:
                raise
            sleep(random.uniform(0, base_delay * 2 ** attempt))
