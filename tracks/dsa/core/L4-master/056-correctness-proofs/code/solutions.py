from bisect import insort


def partition(numbers, pivot):
    """Completion problem: values < pivot end up in front. Returns how many there are."""
    boundary = 0
    for index in range(len(numbers)):
        if numbers[index] < pivot:
            numbers[boundary], numbers[index] = numbers[index], numbers[boundary]
            boundary += 1
        assert all(n < pivot for n in numbers[:boundary])
        assert all(n >= pivot for n in numbers[boundary:index + 1])
    return boundary


def total_wait(durations):
    """Exercise 1: total waiting time when jobs run in the given order."""
    waited = clock = 0
    for duration in durations:
        waited += clock
        clock += duration
    return waited


def best_order(durations):
    return sorted(durations)


def insertion_sort(numbers):
    """Exercise 2: invariant: `done` is sorted and holds exactly the numbers seen so far."""
    done = []
    for number in numbers:
        insort(done, number)
        assert done == sorted(done)
    return done
