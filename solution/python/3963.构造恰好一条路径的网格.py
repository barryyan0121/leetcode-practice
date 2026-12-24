"""3963. 构造恰好一条路径的网格"""


class Solution:
    def createGrid(self, m: int, n: int) -> list[str]:
        grid = ["." * n]
        row = "#" * (n - 1) + "."
        for _ in range(1, m):
            grid.append(row)
        return grid


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (2, 3),
        (3, 3),
        (1, 4),
    ]
    for idx, (m, n) in enumerate(test_cases):
        g = sol.createGrid(m, n)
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
        assert dp[m - 1][n - 1] == 1, f"Case {idx} failed: paths={dp[m-1][n-1]}"
    print("All test cases passed!")
