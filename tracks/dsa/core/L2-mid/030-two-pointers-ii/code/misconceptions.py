def three_sum_without_skip(nums):
    nums, result = sorted(nums), []
    for i in range(len(nums)):
        left, right = i + 1, len(nums) - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total == 0:
                result.append([nums[i], nums[left], nums[right]])
            if total <= 0:
                left += 1
            else:
                right -= 1
    return result


def max_area_moves_taller(heights):
    left, right, best = 0, len(heights) - 1, 0
    while left < right:
        best = max(best, (right - left) * min(heights[left], heights[right]))
        if heights[left] > heights[right]:
            left += 1
        else:
            right -= 1
    return best


print("no skip:", three_sum_without_skip([-1, -1, 0, 1, 1]))
print("move taller:", max_area_moves_taller([1, 6, 2, 6]), "expected 12")
