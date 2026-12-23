"""1911. 最大交替子序列和"""


class Solution:
    def maxAlternatingSum(self, nums: list[int]) -> int:
        even = 0
        odd = 0
        for x in nums:
            even, odd = max(even, odd + x), max(odd, even - x)
        return even


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([4, 2, 5, 3], 7),
        ([5, 6, 7, 8], 8),
        ([6, 2, 1, 2, 4, 5], 10),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.maxAlternatingSum(nums)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
