"""3745. 三元素表达式的最大值"""


class Solution:
    def maximizeExpressionOfThree(self, nums: list[int]) -> int:
        nums_sorted = sorted(nums)
        return nums_sorted[-1] + nums_sorted[-2] - nums_sorted[0]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 4, 2, 5], 8),
        ([-2, 0, 5, -2, 4], 11),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.maximizeExpressionOfThree(nums)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
