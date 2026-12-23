"""2529. 正整数和负整数的最大计数"""

from bisect import bisect_left, bisect_right


class Solution:
    def maximumCount(self, nums: list[int]) -> int:
        neg = bisect_left(nums, 0)
        pos = len(nums) - bisect_right(nums, 0)
        return max(neg, pos)


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([-2, -1, -1, 1, 2, 3], 3),
        ([-3, -2, -1, 0, 0, 1, 2], 3),
        ([5, 20, 66, 1314], 4),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = solution.maximumCount(nums)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
