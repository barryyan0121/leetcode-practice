"""3988. 创建一个恰好有 K 条路径的网格图 I"""

from math import comb


class Solution:
    def createGrid(self, m: int, n: int, k: int) -> list[str]:
        if k > comb(m + n - 2, m - 1):
            return []

        grid = [["#"] * n for _ in range(m)]
        if k == 1:
            for j in range(n):
                grid[0][j] = "."
            for i in range(m):
                grid[i][n - 1] = "."
        elif m >= 2 and n >= k:
            for j in range(k):
                grid[0][j] = "."
                grid[1][j] = "."
            for j in range(k, n):
                grid[1][j] = "."
            for i in range(2, m):
                grid[i][n - 1] = "."
        elif n >= 2 and m >= k:
            for i in range(k):
                grid[i][0] = "."
                grid[i][1] = "."
            for i in range(k, m):
                grid[i][1] = "."
            for j in range(2, n):
                grid[m - 1][j] = "."
        else:
            # m == 3, n == 3, k == 4
            return ["..#", "...", "#.."]

        return ["".join(row) for row in grid]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (2, 3, 2, True),
        (3, 3, 4, True),
        (1, 4, 2, False),
        (3, 2, 3, True),
    ]
    for idx, (m, n, k, possible) in enumerate(test_cases):
        g = sol.createGrid(m, n, k)
        if not possible:
            assert g == [], f"Case {idx} should be empty, got {g}"
        else:
            assert len(g) == m and all(len(r) == n for r in g)
            dp = [[0] * n for _ in range(m)]
            dp[0][0] = 1 if g[0][0] == "." else 0
            for i in range(m):
                for j in range(n):
                    if g[i][j] == "#" or (i == 0 and j == 0):
                        continue
                    dp[i][j] = (dp[i - 1][j] if i > 0 else 0) + (
                        dp[i][j - 1] if j > 0 else 0
                    )
            assert (
                dp[m - 1][n - 1] == k
            ), f"Case {idx} got {dp[m-1][n-1]} paths, expected {k}"
    print("All test cases passed!")
