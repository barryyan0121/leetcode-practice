"""1800. 最大升序子数组和"""


class Solution:
    def maxAscendingSum(self, nums: list[int]) -> int:
        ans = cur = nums[0]
        for i in range(1, len(nums)):
            if nums[i] > nums[i - 1]:
                cur += nums[i]
            else:
                cur = nums[i]
            if cur > ans:
                ans = cur
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([10, 20, 30, 5, 10, 50], 65),
        ([10, 20, 30, 40, 50], 150),
        ([12, 17, 15, 13, 10, 11, 12], 33),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.maxAscendingSum(nums)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
