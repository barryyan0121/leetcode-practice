"""3905. 多源图像渲染"""

from collections import deque


class Solution:
    def colorGrid(
        self, n: int, m: int, sources: list[list[int]]
    ) -> list[list[int]]:
        grid = [[0] * m for _ in range(n)]
        sources.sort(key=lambda x: -x[2])
        q: deque[tuple[int, int]] = deque()
        for r, c, color in sources:
            grid[r][c] = color
            q.append((r, c))

        dirs = ((-1, 0), (1, 0), (0, -1), (0, 1))
        while q:
            r, c = q.popleft()
            color = grid[r][c]
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < m and grid[nr][nc] == 0:
                    grid[nr][nc] = color
                    q.append((nr, nc))
        return grid


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (3, 3, [[0, 0, 1], [2, 2, 2]], [[1, 1, 2], [1, 2, 2], [2, 2, 2]]),
        (3, 3, [[0, 1, 3], [1, 1, 5]], [[3, 3, 3], [5, 5, 5], [5, 5, 5]]),
        (2, 2, [[1, 1, 5]], [[5, 5], [5, 5]]),
    ]
    for idx, (n, m, sources, expected) in enumerate(test_cases):
        result = sol.colorGrid(n, m, [s[:] for s in sources])
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
