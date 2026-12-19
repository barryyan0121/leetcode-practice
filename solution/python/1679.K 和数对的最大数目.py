"""1679. K 和数对的最大数目"""

from collections import Counter


class Solution:
    def maxOperations(self, nums: list[int], k: int) -> int:
        count = Counter()
        ops = 0
        for num in nums:
            comp = k - num
            if count[comp] > 0:
                count[comp] -= 1
                ops += 1
            else:
                count[num] += 1
        return ops


if __name__ == "__main__":
    test_cases = [
        (([1, 2, 3, 4], 5), 2),
        (([3, 1, 3, 4, 3], 6), 1),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().maxOperations(*args) == expected
