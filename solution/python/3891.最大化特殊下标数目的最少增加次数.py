"""3891. 最大化特殊下标数目的最少增加次数"""


class Solution:
    def minIncrease(self, nums: list[int]) -> int:
        n = len(nums)
        dp = [[0, 0] for _ in range(n + 2)]
        for i in range(n - 2, 0, -1):
            cost = max(0, max(nums[i - 1], nums[i + 1]) + 1 - nums[i])
            dp[i][0] = cost + dp[i + 2][0]
            dp[i][1] = min(cost + dp[i + 2][1], dp[i + 1][0])
        return dp[1][1 - (n & 1)]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 2, 2], 1),
        ([2, 1, 1, 3], 2),
        ([5, 2, 1, 4, 3], 4),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = sol.minIncrease(nums)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
