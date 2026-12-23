"""1749. 任意子数组和的绝对值的最大值"""


class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        prefix = 0
        max_p = 0
        min_p = 0
        for x in nums:
            prefix += x
            if prefix > max_p:
                max_p = prefix
            if prefix < min_p:
                min_p = prefix
        return max_p - min_p


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, -3, 2, 3, -4], 5),
        ([2, -5, 1, -4, 3, -2], 8),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.maxAbsoluteSum(nums)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
