"""2369. 检查数组是否存在有效划分"""


class Solution:
    def validPartition(self, nums: list[int]) -> bool:
        n = len(nums)
        dp = [False] * (n + 1)
        dp[0] = True
        for i in range(2, n + 1):
            if dp[i - 2] and nums[i - 1] == nums[i - 2]:
                dp[i] = True
            elif i >= 3 and dp[i - 3]:
                if nums[i - 1] == nums[i - 2] == nums[i - 3]:
                    dp[i] = True
                elif nums[i - 1] == nums[i - 2] + 1 == nums[i - 3] + 2:
                    dp[i] = True
        return dp[n]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([4, 4, 4, 5, 6], True),
        ([1, 1, 1, 2], False),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.validPartition(nums)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
