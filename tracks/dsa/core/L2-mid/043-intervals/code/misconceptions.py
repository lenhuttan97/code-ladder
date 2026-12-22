from solutions import erase_overlap, merge


def merge_without_max(intervals):
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = end
        else:
            merged.append([start, end])
    return merged


def erase_sorted_by_start(intervals):
    kept, last_end = 0, float("-inf")
    for start, end in sorted(intervals):
        if start >= last_end:
            kept, last_end = kept + 1, end
    return len(intervals) - kept


def rooms_start_before_end(meetings):
    events = [(start, 0, 1) for start, _ in meetings] + [(end, 1, -1) for _, end in meetings]
    rooms = busiest = 0
    for _, _, change in sorted(events):
        rooms += change
        busiest = max(busiest, rooms)
    return busiest


print("no max:", merge_without_max([[1, 9], [2, 3]]), "| correct:", merge([[1, 9], [2, 3]]))
print("sort by start:", erase_sorted_by_start([[1, 9], [2, 3], [4, 5]]), "| correct:", erase_overlap([[1, 9], [2, 3], [4, 5]]))
print("back-to-back meetings need", rooms_start_before_end([[9, 10], [10, 11]]), "rooms? expected 1")
