from solutions import max_subarray, min_jumps


def max_subarray_starts_at_zero(nums):
    best = ending_here = 0
    for value in nums:
        ending_here = max(0, ending_here + value)
        best = max(best, ending_here)
    return best


def jumps_take_longest(nums):
    position = jumps = 0
    while position < len(nums) - 1:
        position += nums[position]
        jumps += 1
    return jumps


print("start at 0:", max_subarray_starts_at_zero([-3, -1, -2]), "| correct:", max_subarray([-3, -1, -2]))
print("longest jump first:", jumps_take_longest([2, 4, 1, 1, 1, 0]), "| correct:", min_jumps([2, 4, 1, 1, 1, 0]))
