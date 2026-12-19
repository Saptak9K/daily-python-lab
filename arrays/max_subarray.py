"""Maximum Subarray (Kadane's algorithm).

Problem: return the largest sum of any non-empty contiguous subarray.

Approach: track the best sum of a subarray ending at the current element
(either extend the previous one or start fresh) and the best seen overall.

Complexity: O(n) time, O(1) space.
"""


def max_subarray(nums: list[int]) -> int:
    if not nums:
        raise ValueError("nums must be non-empty")
    best = current = nums[0]
    for n in nums[1:]:
        current = max(n, current + n)
        best = max(best, current)
    return best
