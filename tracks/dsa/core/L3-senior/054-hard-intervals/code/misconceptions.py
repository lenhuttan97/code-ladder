import heapq

from solutions import min_interval


def heap_by_end(intervals, queries):
    waiting, active, answers, opened = sorted(intervals), [], {}, 0
    for query in sorted(queries):
        while opened < len(waiting) and waiting[opened][0] <= query:
            start, end = waiting[opened]
            heapq.heappush(active, (end, end - start + 1))
            opened += 1
        while active and active[0][0] < query:
            heapq.heappop(active)
        answers[query] = active[0][1] if active else -1
    return [answers[query] for query in queries]


def answers_in_sorted_order(intervals, queries):
    return min_interval(intervals, sorted(queries))


intervals = [[1, 6], [5, 7]]
print("heap by end:", heap_by_end(intervals, [5]), "expected", min_interval(intervals, [5]))
print("sorted answers:", answers_in_sorted_order(intervals, [7, 1]), "expected", min_interval(intervals, [7, 1]))
