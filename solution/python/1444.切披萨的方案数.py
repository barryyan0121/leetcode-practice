"""1444. 切披萨的方案数"""

from functools import lru_cache


class Solution:
    def ways(self, pizza: list[str], k: int) -> int:
        mod = 10**9 + 7
        rows, cols = len(pizza), len(pizza[0])
        apples = [[0] * (cols + 1) for _ in range(rows + 1)]
        for r in range(rows - 1, -1, -1):
            for c in range(cols - 1, -1, -1):
                apples[r][c] = (
                    (1 if pizza[r][c] == "A" else 0)
                    + apples[r + 1][c]
                    + apples[r][c + 1]
                    - apples[r + 1][c + 1]
                )

        @lru_cache(maxsize=None)
        def dfs(r: int, c: int, rem: int) -> int:
            if apples[r][c] == 0:
                return 0
            if rem == 1:
                return 1
            total = 0
            for nr in range(r + 1, rows):
                if apples[r][c] - apples[nr][c] > 0:
                    total = (total + dfs(nr, c, rem - 1)) % mod
            for nc in range(c + 1, cols):
                if apples[r][c] - apples[r][nc] > 0:
                    total = (total + dfs(r, nc, rem - 1)) % mod
            return total

        return dfs(0, 0, k)


if __name__ == "__main__":
    test_cases = [
        ((["A..", "AAA", "..."], 3), 3),
        ((["A..", "AA.", "..."], 3), 1),
        ((["A..", "A..", "..."], 1), 1),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().ways(*args) == expected
