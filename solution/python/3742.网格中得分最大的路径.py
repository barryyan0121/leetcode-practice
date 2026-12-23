"""3742. 网格中得分最大的路径"""


class Solution:
    def maxPathScore(self, grid: list[list[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        neg = -(10**9)
        max_k = min(k, m + n - 1)
        prev = [[neg] * (max_k + 1) for _ in range(n)]

        for i in range(m):
            cur = [[neg] * (max_k + 1) for _ in range(n)]
            for j in range(n):
                val = grid[i][j]
                cost = 0 if val == 0 else 1
                if i == 0 and j == 0:
                    if cost <= max_k:
                        cur[0][cost] = val
                    continue
                for c in range(cost, max_k + 1):
                    best = neg
                    if i > 0 and prev[j][c - cost] > best:
                        best = prev[j][c - cost]
                    if j > 0 and cur[j - 1][c - cost] > best:
                        best = cur[j - 1][c - cost]
                    if best != neg:
                        cur[j][c] = best + val
            prev = cur

        ans = max(prev[n - 1])
        return -1 if ans < 0 else ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[0, 1], [2, 0]], 1, 2),
        ([[0, 1], [1, 2]], 1, -1),
    ]
    for i, (grid, k, expected) in enumerate(test_cases):
        result = sol.maxPathScore(grid, k)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
