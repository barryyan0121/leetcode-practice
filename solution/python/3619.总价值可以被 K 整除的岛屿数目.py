"""3619. 总价值可以被 K 整除的岛屿数目"""

from collections import deque


class Solution:
    def countIslands(self, grid: list[list[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        visited = [[False] * n for _ in range(m)]
        ans = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] > 0 and not visited[i][j]:
                    total = 0
                    q = deque([(i, j)])
                    visited[i][j] = True
                    while q:
                        r, c = q.popleft()
                        total += grid[r][c]
                        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                            nr, nc = r + dr, c + dc
                            if (
                                0 <= nr < m
                                and 0 <= nc < n
                                and grid[nr][nc] > 0
                                and not visited[nr][nc]
                            ):
                                visited[nr][nc] = True
                                q.append((nr, nc))
                    if total % k == 0:
                        ans += 1
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (
            [
                [0, 2, 1, 0, 0],
                [0, 5, 0, 0, 5],
                [0, 0, 1, 0, 0],
                [0, 1, 4, 7, 0],
                [0, 2, 0, 0, 8],
            ],
            5,
            2,
        ),
        (
            [[1, 3, 0, 2], [2, 0, 0, 3], [0, 4, 1, 0]],
            5,
            2,
        ),
    ]
    for idx, (grid, k, expected) in enumerate(test_cases):
        result = solution.countIslands(grid, k)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
