def merge(intervals: list[list[int]]) -> list[list[int]]:
    merged: list[list[int]] = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


def erase_overlap(intervals: list[list[int]]) -> int:
    kept = 0
    last_end = float("-inf")
    for start, end in sorted(intervals, key=lambda interval: interval[1]):
        if start >= last_end:
            kept += 1
            last_end = end
    return len(intervals) - kept


def insert(intervals: list[list[int]], new: list[int]) -> list[list[int]]:
    """intervals are sorted and do not overlap."""
    start, end = new
    before = [interval for interval in intervals if interval[1] < start]
    after = [interval for interval in intervals if interval[0] > end]
    touching = intervals[len(before):len(intervals) - len(after)]
    if touching:
        start = min(start, touching[0][0])
        end = max(end, touching[-1][1])
    return [*before, [start, end], *after]


def can_attend_all(meetings: list[list[int]]) -> bool:
    meetings = sorted(meetings)
    return all(current[0] >= previous[1] for previous, current in zip(meetings, meetings[1:]))


def min_meeting_rooms(meetings: list[list[int]]) -> int:
    events = [(start, 1) for start, _ in meetings] + [(end, -1) for _, end in meetings]
    rooms = busiest = 0
    for _, change in sorted(events):
        rooms += change
        busiest = max(busiest, rooms)
    return busiest
