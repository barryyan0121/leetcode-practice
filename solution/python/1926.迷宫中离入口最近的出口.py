"""1926. 迷宫中离入口最近的出口"""

from collections import deque


class Solution:
    def nearestExit(self, maze: list[list[str]], entrance: list[int]) -> int:
        m, n = len(maze), len(maze[0])
        sr, sc = entrance
        q: deque[tuple[int, int, int]] = deque([(sr, sc, 0)])
        visited = {(sr, sc)}
        while q:
            r, c, d = q.popleft()
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < m
                    and 0 <= nc < n
                    and maze[nr][nc] == "."
                    and (nr, nc) not in visited
                ):
                    if nr == 0 or nr == m - 1 or nc == 0 or nc == n - 1:
                        return d + 1
                    visited.add((nr, nc))
                    q.append((nr, nc, d + 1))
        return -1


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([["+", "+", ".", "+"], [".", ".", ".", "+"], ["+", "+", "+", "."]], [1, 2], 1),
        ([["+", "+", "+"], [".", ".", "."], ["+", "+", "+"]], [1, 0], 2),
        ([[".", "+"]], [0, 0], -1),
    ]
    for i, (maze, entrance, expected) in enumerate(test_cases):
        result = sol.nearestExit(maze, entrance)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
