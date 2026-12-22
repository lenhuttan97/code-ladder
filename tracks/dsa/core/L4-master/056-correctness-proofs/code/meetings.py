from itertools import combinations


def by_end(meeting):
    return meeting[1]


def by_start(meeting):
    return meeting[0]


def by_length(meeting):
    return meeting[1] - meeting[0]


def greedy(meetings, key):
    chosen = []
    for meeting in sorted(meetings, key=key):
        if all(meeting[0] >= end or meeting[1] <= start for start, end in chosen):
            chosen.append(meeting)
    return sorted(chosen)


def best_by_brute_force(meetings):
    for size in range(len(meetings), 0, -1):
        for group in combinations(sorted(meetings), size):
            if all(a[1] <= b[0] for a, b in zip(group, group[1:])):
                return size
    return 0
