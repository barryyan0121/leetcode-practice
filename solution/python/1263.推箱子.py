"""1263. 推箱子"""

from collections import deque


class Solution:
    def minPushBox(self, grid: list[list[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        bx = by = px = py = tx = ty = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "B":
                    bx, by = r, c
                elif grid[r][c] == "S":
                    px, py = r, c
                elif grid[r][c] == "T":
                    tx, ty = r, c

        def valid(r: int, c: int) -> bool:
            return 0 <= r < rows and 0 <= c < cols and grid[r][c] != "#"

        start = (bx, by, px, py)
        dist: dict[tuple[int, int, int, int], int] = {start: 0}
        dq = deque([start])

        while dq:
            cbx, cby, cpx, cpy = dq.popleft()
            d = dist[(cbx, cby, cpx, cpy)]
            if (cbx, cby) == (tx, ty):
                return d

            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                npx, npy = cpx + dr, cpy + dc
                if not valid(npx, npy):
                    continue
                if (npx, npy) == (cbx, cby):
                    nbx, nby = cbx + dr, cby + dc
                    if not valid(nbx, nby):
                        continue
                    nxt = (nbx, nby, npx, npy)
                    if d + 1 < dist.get(nxt, float("inf")):
                        dist[nxt] = d + 1
                        dq.append(nxt)
                else:
                    nxt = (cbx, cby, npx, npy)
                    if d < dist.get(nxt, float("inf")):
                        dist[nxt] = d
                        dq.appendleft(nxt)

        return -1


if __name__ == "__main__":
    test_cases = [
        (
            [
                ["#", "#", "#", "#", "#", "#"],
                ["#", "T", "#", "#", "#", "#"],
                ["#", ".", ".", "B", ".", "#"],
                ["#", ".", "#", "#", ".", "#"],
                ["#", ".", ".", ".", "S", "#"],
                ["#", "#", "#", "#", "#", "#"],
            ],
            3,
        ),
        (
            [
                ["#", "#", "#", "#", "#", "#"],
                ["#", "T", "#", "#", "#", "#"],
                ["#", ".", ".", "B", ".", "#"],
                ["#", "#", "#", "#", ".", "#"],
                ["#", ".", ".", ".", "S", "#"],
                ["#", "#", "#", "#", "#", "#"],
            ],
            -1,
        ),
        (
            [
                ["#", "#", "#", "#", "#", "#"],
                ["#", "T", ".", ".", "#", "#"],
                ["#", ".", "#", "B", ".", "#"],
                ["#", ".", ".", ".", ".", "#"],
                ["#", ".", ".", ".", "S", "#"],
                ["#", "#", "#", "#", "#", "#"],
            ],
            5,
        ),
    ]
    for _, (grid, expected) in enumerate(test_cases):
        assert Solution().minPushBox(grid) == expected
