import heapq


def min_interval(intervals: list[list[int]], queries: list[int]) -> list[int]:
    waiting = sorted(intervals)
    answers = {}
    active: list[tuple[int, int]] = []
    opened = 0
    for query in sorted(set(queries)):
        while opened < len(waiting) and waiting[opened][0] <= query:
            start, end = waiting[opened]
            heapq.heappush(active, (end - start + 1, end))
            opened += 1
        while active and active[0][1] < query:
            heapq.heappop(active)
        answers[query] = active[0][0] if active else -1
    return [answers[query] for query in queries]


def count_active(intervals: list[list[int]], queries: list[int]) -> list[int]:
    starts = sorted(start for start, _ in intervals)
    ends = sorted(end for _, end in intervals)
    answers = {}
    opened = closed = 0
    for query in sorted(set(queries)):
        while opened < len(starts) and starts[opened] <= query:
            opened += 1
        while closed < len(ends) and ends[closed] < query:
            closed += 1
        answers[query] = opened - closed
    return [answers[query] for query in queries]


def employee_free_time(schedules: list[list[list[int]]]) -> list[list[int]]:
    free = []
    busy_until = None
    for start, end in sorted(shift for schedule in schedules for shift in schedule):
        if busy_until is not None and start > busy_until:
            free.append([busy_until, start])
        busy_until = end if busy_until is None else max(busy_until, end)
    return free


def skyline(buildings: list[list[int]]) -> list[list[int]]:
    waiting = sorted(buildings)
    active: list[tuple[int, int]] = []
    result: list[list[int]] = []
    opened = 0
    for x in sorted({edge for left, right, _ in buildings for edge in (left, right)}):
        while opened < len(waiting) and waiting[opened][0] <= x:
            _, right, height = waiting[opened]
            heapq.heappush(active, (-height, right))
            opened += 1
        while active and active[0][1] <= x:
            heapq.heappop(active)
        height = -active[0][0] if active else 0
        if not result or result[-1][1] != height:
            result.append([x, height])
    return result
