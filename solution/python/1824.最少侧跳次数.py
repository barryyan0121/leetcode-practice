"""1824. 最少侧跳次数"""


class Solution:
    def minSideJumps(self, obstacles: list[int]) -> int:
        inf = 10**9
        dp = [1, 0, 1]
        for obs in obstacles[1:]:
            if obs > 0:
                dp[obs - 1] = inf
            best = min(dp)
            for lane in range(3):
                if lane != obs - 1 and dp[lane] > best + 1:
                    dp[lane] = best + 1
        return min(dp)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([0, 1, 2, 3, 0], 2),
        ([0, 1, 1, 3, 3, 0], 0),
        ([0, 2, 1, 0, 3, 0], 2),
    ]
    for i, (obstacles, expected) in enumerate(test_cases):
        result = sol.minSideJumps(obstacles)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
