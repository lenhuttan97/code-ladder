from collections import Counter


def max_subarray(nums: list[int]) -> int:
    best = ending_here = nums[0]
    for value in nums[1:]:
        ending_here = max(value, ending_here + value)
        best = max(best, ending_here)
    return best


def can_jump(nums: list[int]) -> bool:
    farthest = 0
    for i, jump in enumerate(nums):
        if i > farthest:
            return False
        farthest = max(farthest, i + jump)
    return True


def min_jumps(nums: list[int]) -> int:
    """The last index is always reachable."""
    jumps = 0
    current_end = 0
    farthest = 0
    for i in range(len(nums) - 1):
        farthest = max(farthest, i + nums[i])
        if i == current_end:
            jumps += 1
            current_end = farthest
    return jumps


def can_complete_circuit(gas: list[int], cost: list[int]) -> int:
    if sum(gas) < sum(cost):
        return -1
    start = 0
    tank = 0
    for i in range(len(gas)):
        tank += gas[i] - cost[i]
        if tank < 0:
            start = i + 1
            tank = 0
    return start


def is_straight_hand(hand: list[int], group_size: int) -> bool:
    if len(hand) % group_size:
        return False
    counts = Counter(hand)
    for card in sorted(counts):
        amount = counts[card]
        if amount > 0:
            for needed in range(card, card + group_size):
                if counts[needed] < amount:
                    return False
                counts[needed] -= amount
    return True


def merge_triplets(triplets: list[list[int]], target: list[int]) -> bool:
    matched = set()
    for triplet in triplets:
        if all(value <= goal for value, goal in zip(triplet, target)):
            matched |= {i for i in range(3) if triplet[i] == target[i]}
    return len(matched) == 3


def partition_labels(s: str) -> list[int]:
    last = {char: i for i, char in enumerate(s)}
    sizes = []
    start = end = 0
    for i, char in enumerate(s):
        end = max(end, last[char])
        if i == end:
            sizes.append(end - start + 1)
            start = i + 1
    return sizes


def check_valid_string(s: str) -> bool:
    fewest_open = most_open = 0
    for char in s:
        fewest_open += 1 if char == "(" else -1
        most_open += -1 if char == ")" else 1
        if most_open < 0:
            return False
        fewest_open = max(fewest_open, 0)
    return fewest_open == 0
