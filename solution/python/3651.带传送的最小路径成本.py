"""3651. 带传送的最小路径成本"""


class Solution:
    def minCost(self, grid: list[list[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        inf = 10**18
        max_val = max(max(row) for row in grid)

        dp = [[inf] * n for _ in range(m)]
        dp[0][0] = 0

        def relax() -> None:
            for i in range(m):
                for j in range(n):
                    val = grid[i][j]
                    cur = dp[i][j]
                    if i > 0 and dp[i - 1][j] + val < cur:
                        cur = dp[i - 1][j] + val
                    if j > 0 and dp[i][j - 1] + val < cur:
                        cur = dp[i][j - 1] + val
                    dp[i][j] = cur

        relax()
        for _ in range(k):
            min_by_val = [inf] * (max_val + 1)
            for i in range(m):
                for j in range(n):
                    v = grid[i][j]
                    if dp[i][j] < min_by_val[v]:
                        min_by_val[v] = dp[i][j]
            # Suffix minimum: can teleport from any cell with value >= v
            suf_min = [inf] * (max_val + 2)
            for v in range(max_val, -1, -1):
                suf_min[v] = min(suf_min[v + 1], min_by_val[v])
            for i in range(m):
                for j in range(n):
                    if suf_min[grid[i][j]] < dp[i][j]:
                        dp[i][j] = suf_min[grid[i][j]]
            relax()

        return dp[m - 1][n - 1]


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([[1, 3, 3], [2, 5, 4], [4, 3, 5]], 2, 7),
        ([[1, 2], [2, 3], [3, 4]], 1, 9),
    ]
    for idx, (grid, k, expected) in enumerate(test_cases):
        result = solution.minCost(grid, k)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
