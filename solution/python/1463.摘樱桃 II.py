"""1463. 摘樱桃 II"""

from functools import lru_cache


class Solution:
    def cherryPickup(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])

        @lru_cache(maxsize=None)
        def dfs(r: int, c1: int, c2: int) -> int:
            if c1 < 0 or c1 >= cols or c2 < 0 or c2 >= cols:
                return -(10**9)
            cherries = grid[r][c1] if c1 == c2 else grid[r][c1] + grid[r][c2]
            if r == rows - 1:
                return cherries
            best_next = 0
            for d1 in (-1, 0, 1):
                for d2 in (-1, 0, 1):
                    val = dfs(r + 1, c1 + d1, c2 + d2)
                    if val > best_next:
                        best_next = val
            return cherries + best_next

        return dfs(0, 0, cols - 1)


if __name__ == "__main__":
    test_cases = [
        ([[3, 1, 1], [2, 5, 1], [1, 5, 5], [2, 1, 1]], 24),
        (
            [
                [1, 0, 0, 0, 0, 0, 1],
                [2, 0, 0, 0, 0, 3, 0],
                [2, 0, 9, 0, 0, 0, 0],
                [0, 3, 0, 5, 4, 0, 0],
                [1, 0, 2, 3, 0, 0, 6],
            ],
            28,
        ),
    ]
    for _, (grid, expected) in enumerate(test_cases):
        assert Solution().cherryPickup(grid) == expected
