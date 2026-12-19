"""1659. 最大化网格幸福感"""

from functools import lru_cache


class Solution:
    def getMaxGridHappiness(
        self, m: int, n: int, introvertsCount: int, extrovertsCount: int
    ) -> int:
        if m < n:
            m, n = n, m
        total_cells = m * n
        pow3 = 3 ** (n - 1)
        score = ((0, 0, 0), (0, -60, -10), (0, -10, 40))

        @lru_cache(maxsize=None)
        def dfs(pos: int, prev_mask: int, intro: int, extro: int) -> int:
            if pos == total_cells or (intro == 0 and extro == 0):
                return 0
            r, c = divmod(pos, n)
            up = prev_mask // pow3
            left = prev_mask % 3 if c > 0 else 0
            next_base = (prev_mask % pow3) * 3

            best = dfs(pos + 1, next_base, intro, extro)
            if intro > 0:
                gain = 120 + score[1][up] + score[1][left]
                best = max(best, gain + dfs(pos + 1, next_base + 1, intro - 1, extro))
            if extro > 0:
                gain = 40 + score[2][up] + score[2][left]
                best = max(best, gain + dfs(pos + 1, next_base + 2, intro, extro - 1))
            return best

        return dfs(0, 0, introvertsCount, extrovertsCount)


if __name__ == "__main__":
    test_cases = [
        ((2, 3, 1, 2), 240),
        ((3, 1, 2, 1), 260),
        ((2, 2, 4, 0), 240),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().getMaxGridHappiness(*args) == expected
