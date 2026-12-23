# module: how many forward passes a server needs, with static and with continuous batching


def static_batching(lengths, slots):
    """Fill the slots, wait until the longest request finishes, then take the next group."""
    steps = sum(max(lengths[i : i + slots]) for i in range(0, len(lengths), slots))
    return steps, sum(lengths) / (steps * slots)


def continuous_batching(lengths, slots):
    """A finished request frees its slot at once and the next waiting request takes it."""
    waiting, running, steps = list(lengths), [], 0
    while waiting or running:
        while waiting and len(running) < slots:
            running.append(waiting.pop(0))
        running = [left - 1 for left in running if left > 1]
        steps += 1
    return steps, sum(lengths) / (steps * slots)
