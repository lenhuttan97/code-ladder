import heapq


def merge_streams(streams):
    heap = [(stream[0], which, 0) for which, stream in enumerate(streams) if stream]
    heapq.heapify(heap)
    result = []
    while heap:
        value, which, index = heapq.heappop(heap)
        result.append(value)
        if index + 1 < len(streams[which]):
            heapq.heappush(heap, (streams[which][index + 1], which, index + 1))
    return result


if __name__ == "__main__":
    print(merge_streams([[1, 5], [2, 6], [3]]))
