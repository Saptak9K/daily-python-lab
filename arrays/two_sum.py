"""Two Sum.

Problem: given a list of integers and a target, return the indices of the two
numbers that add up to the target. Exactly one solution is assumed to exist;
raise ValueError otherwise.

Approach: one pass with a hash map from value -> index. For each number, check
whether its complement was already seen.

Complexity: O(n) time, O(n) space.
"""


def two_sum(nums: list[int], target: int) -> tuple[int, int]:
    seen: dict[int, int] = {}
    for i, n in enumerate(nums):
        j = seen.get(target - n)
        if j is not None:
            return j, i
        seen[n] = i
    raise ValueError("no two numbers add up to target")
