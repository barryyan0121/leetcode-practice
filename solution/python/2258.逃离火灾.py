"""2258. 逃离火灾"""

from collections import deque


class Solution:
    def maximumMinutes(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        inf = 10**9 + 7
        fire = [[inf] * n for _ in range(m)]
        q: deque[tuple[int, int]] = deque()
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    fire[r][c] = 0
                    q.append((r, c))

        while q:
            r, c = q.popleft()
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < m
                    and 0 <= nc < n
                    and grid[nr][nc] == 0
                    and fire[nr][nc] == inf
                ):
                    fire[nr][nc] = fire[r][c] + 1
                    q.append((nr, nc))

        def can_reach(wait: int) -> bool:
            if wait >= fire[0][0]:
                return False
            visited = [[False] * n for _ in range(m)]
            visited[0][0] = True
            dq: deque[tuple[int, int, int]] = deque([(0, 0, wait)])
            while dq:
                r, c, t = dq.popleft()
                nt = t + 1
                for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    nr, nc = r + dr, c + dc
                    if (
                        0 <= nr < m
                        and 0 <= nc < n
                        and grid[nr][nc] == 0
                        and not visited[nr][nc]
                    ):
                        if nr == m - 1 and nc == n - 1:
                            if nt <= fire[nr][nc]:
                                return True
                        elif nt < fire[nr][nc]:
                            visited[nr][nc] = True
                            dq.append((nr, nc, nt))
            return False

        if not can_reach(0):
            return -1
        if can_reach(m * n):
            return 10**9

        lo, hi = 0, m * n
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if can_reach(mid):
                lo = mid
            else:
                hi = mid - 1
        return lo


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (
            [
                [0, 2, 0, 0, 0, 0, 0],
                [0, 0, 0, 2, 2, 1, 0],
                [0, 2, 0, 0, 1, 2, 0],
                [0, 0, 2, 2, 2, 0, 2],
                [0, 0, 0, 0, 0, 0, 0],
            ],
            3,
        ),
        ([[0, 0, 0, 0], [0, 1, 2, 0], [0, 2, 0, 0]], -1),
        ([[0, 0, 0], [2, 2, 0], [1, 2, 0]], 10**9),
    ]
    for i, (grid, expected) in enumerate(test_cases):
        result = sol.maximumMinutes(grid)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
