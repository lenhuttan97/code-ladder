from solutions import find_median, largest_rectangle


def rectangle_without_final_bar(heights):
    best, waiting = 0, []
    for right, height in enumerate(heights):
        while waiting and heights[waiting[-1]] >= height:
            shortest = heights[waiting.pop()]
            left = waiting[-1] if waiting else -1
            best = max(best, shortest * (right - left - 1))
        waiting.append(right)
    return best


def rectangle_width_from_popped(heights):
    best, waiting = 0, []
    for right in range(len(heights) + 1):
        height = heights[right] if right < len(heights) else 0
        while waiting and heights[waiting[-1]] >= height:
            popped = waiting.pop()
            best = max(best, heights[popped] * (right - popped))
        waiting.append(right)
    return best


def median_of_medians(a, b):
    return (find_median(a, []) + find_median(b, [])) / 2


print("no final bar:", rectangle_without_final_bar([1, 2, 3]), "expected", largest_rectangle([1, 2, 3]))
print("width from popped bar:", rectangle_width_from_popped([2, 1, 2]), "expected", largest_rectangle([2, 1, 2]))
print("median of medians:", median_of_medians([1, 2, 3], [10]), "expected", find_median([1, 2, 3], [10]))
