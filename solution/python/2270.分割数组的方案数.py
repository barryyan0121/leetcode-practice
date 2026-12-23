"""2270. 分割数组的方案数"""


class Solution:
    def waysToSplitArray(self, nums: list[int]) -> int:
        total = sum(nums)
        left_sum = 0
        ans = 0
        for x in nums[:-1]:
            left_sum += x
            if left_sum >= total - left_sum:
                ans += 1
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([10, 4, -8, 7], 2),
        ([2, 3, 1, 0], 2),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.waysToSplitArray(nums)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
