"""2341. 数组能形成多少数对"""

from collections import Counter


class Solution:
    def numberOfPairs(self, nums: list[int]) -> list[int]:
        cnt = Counter(nums)
        pairs = sum(v // 2 for v in cnt.values())
        leftover = sum(v % 2 for v in cnt.values())
        return [pairs, leftover]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 3, 2, 1, 3, 2, 2], [3, 1]),
        ([1, 1], [1, 0]),
        ([0], [0, 1]),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.numberOfPairs(nums)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
