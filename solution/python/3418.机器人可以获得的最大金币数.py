"""3418. 机器人可以获得的最大金币数"""


class Solution:
    def maximumAmount(self, coins: list[list[int]]) -> int:
        m, n = len(coins), len(coins[0])
        neg_inf = -(10**18)
        dp = [[[neg_inf] * 3 for _ in range(n)] for _ in range(m)]

        for k in range(3):
            dp[0][0][k] = max(coins[0][0], 0) if k > 0 else coins[0][0]

        for i in range(m):
            for j in range(n):
                if i == 0 and j == 0:
                    continue
                val = coins[i][j]
                for k in range(3):
                    best = neg_inf
                    if i > 0:
                        best = max(best, dp[i - 1][j][k] + val)
                        if k > 0 and val < 0:
                            best = max(best, dp[i - 1][j][k - 1])
                    if j > 0:
                        best = max(best, dp[i][j - 1][k] + val)
                        if k > 0 and val < 0:
                            best = max(best, dp[i][j - 1][k - 1])
                    dp[i][j][k] = best
        return max(dp[m - 1][n - 1])


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([[0, 1, -1], [1, -2, 3], [2, -3, 4]], 8),
        ([[10, 10, 10], [10, 10, 10]], 40),
    ]
    for idx, (coins, expected) in enumerate(test_cases):
        result = solution.maximumAmount(coins)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
