"""Solutions for the exercises."""
from concurrent.futures import FIRST_COMPLETED, FIRST_EXCEPTION, wait


def first_answer(pool, calls):
    """Exercise 1: ask several mirrors, use the first good answer."""
    waiting = {pool.submit(call) for call in calls}
    errors = []
    while waiting:
        done, waiting = wait(waiting, return_when=FIRST_COMPLETED)
        for future in done:
            if error := future.exception():
                errors.append(error)
                continue
            for other in waiting:
                other.cancel()
            return future.result()
    raise ExceptionGroup("every call failed", errors)


def all_or_nothing(pool, work, jobs):
    """Exercise 2: stop starting new jobs as soon as one fails."""
    futures = [pool.submit(work, job) for job in jobs]
    _, waiting = wait(futures, return_when=FIRST_EXCEPTION)
    for future in waiting:
        future.cancel()
    for future in futures:
        if not future.cancelled() and (error := future.exception()):
            raise error
    return [future.result() for future in futures]
