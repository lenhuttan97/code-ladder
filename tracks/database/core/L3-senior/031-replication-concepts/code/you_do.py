"""Solutions for the exercises."""


def pick_new_primary(applied):
    """Exercise 1: promote the replica that applied the most changes."""
    return max(range(len(applied)), key=lambda index: applied[index])


def lost_writes(log_length, applied):
    """Exercise 2: committed changes that no replica received before the crash."""
    return log_length - max(applied)


def usable_replicas(applied, log_length, max_lag):
    """Exercise 3: replicas fresh enough to serve reads."""
    return [index for index, position in enumerate(applied) if log_length - position <= max_lag]
