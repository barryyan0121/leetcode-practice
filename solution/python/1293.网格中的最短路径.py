"""1293. 网格中的最短路径"""

from collections import deque


class Solution:
    def shortestPath(self, grid: list[list[int]], k: int) -> int:
        rows, cols = len(grid), len(grid[0])
        if rows == 1 and cols == 1:
            return 0
        if k >= rows + cols - 3:
            return rows + cols - 2

        best_rem = [[-1] * cols for _ in range(rows)]
        best_rem[0][0] = k
        dq = deque([(0, 0, k, 0)])

        while dq:
            r, c, rem, steps = dq.popleft()
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols:
                    if nr == rows - 1 and nc == cols - 1:
                        return steps + 1
                    nrem = rem - grid[nr][nc]
                    if nrem > best_rem[nr][nc]:
                        best_rem[nr][nc] = nrem
                        dq.append((nr, nc, nrem, steps + 1))

        return -1


if __name__ == "__main__":
    test_cases = [
        (
            (
                [
                    [0, 0, 0],
                    [1, 1, 0],
                    [0, 0, 0],
                    [0, 1, 1],
                    [0, 0, 0],
                ],
                1,
            ),
            6,
        ),
        (
            (
                [
                    [0, 1, 1],
                    [1, 1, 1],
                    [1, 0, 0],
                ],
                1,
            ),
            -1,
        ),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().shortestPath(*args) == expected
