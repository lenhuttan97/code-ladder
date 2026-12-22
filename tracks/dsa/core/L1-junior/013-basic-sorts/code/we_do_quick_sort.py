import random


def partition(items, low, high):
    pivot_index = random.randint(low, high)
    items[pivot_index], items[high] = items[high], items[pivot_index]
    boundary = low
    for i in range(low, high):
        if items[i] < items[high]:
            items[i], items[boundary] = items[boundary], items[i]
            boundary += 1
    items[boundary], items[high] = items[high], items[boundary]
    return boundary


def quick_sort(items, low, high):
    if low >= high:
        return
    pivot = partition(items, low, high)
    quick_sort(items, low, pivot - 1)
    quick_sort(items, pivot + 1, high)


if __name__ == "__main__":
    numbers = [5, 2, 9, 2, 7]
    quick_sort(numbers, 0, len(numbers) - 1)
    print(numbers)
