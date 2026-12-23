"""1696. 跳跃游戏 VI"""

from collections import deque


class Solution:
    def maxResult(self, nums: list[int], k: int) -> int:
        n = len(nums)
        dp = [0] * n
        dp[0] = nums[0]
        dq: deque[int] = deque([0])
        for i in range(1, n):
            while dq and dq[0] < i - k:
                dq.popleft()
            dp[i] = dp[dq[0]] + nums[i]
            while dq and dp[dq[-1]] <= dp[i]:
                dq.pop()
            dq.append(i)
        return dp[-1]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, -1, -2, 4, -7, 3], 2, 7),
        ([10, -5, -2, 4, 0, 3], 3, 17),
        ([1, -5, -20, 4, -1, 3, -6, -3], 2, 0),
    ]
    for i, (nums, k, expected) in enumerate(test_cases):
        result = sol.maxResult(nums, k)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
