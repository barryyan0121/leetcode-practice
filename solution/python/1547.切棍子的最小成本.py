"""1547. 切棍子的最小成本"""


class Solution:
    def minCost(self, n: int, cuts: list[int]) -> int:
        pts = [0] + sorted(cuts) + [n]
        m = len(pts)
        dp = [[0] * m for _ in range(m)]
        for length in range(2, m):
            for i in range(m - length):
                j = i + length
                best = 10**18
                for k in range(i + 1, j):
                    cost = dp[i][k] + dp[k][j]
                    if cost < best:
                        best = cost
                dp[i][j] = best + pts[j] - pts[i]
        return dp[0][m - 1]


if __name__ == "__main__":
    test_cases = [
        ((7, [1, 3, 4, 5]), 16),
        ((9, [5, 6, 1, 4, 2]), 22),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().minCost(*args) == expected
