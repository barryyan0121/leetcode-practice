"""1553. 吃掉 N 个橘子的最少天数"""

from functools import lru_cache


class Solution:
    def minDays(self, n: int) -> int:
        @lru_cache(maxsize=None)
        def dfs(x: int) -> int:
            if x <= 1:
                return x
            return 1 + min(x % 2 + dfs(x // 2), x % 3 + dfs(x // 3))

        return dfs(n)


if __name__ == "__main__":
    test_cases = [
        (10, 4),
        (6, 3),
        (1, 1),
        (56, 6),
    ]
    for _, (n, expected) in enumerate(test_cases):
        assert Solution().minDays(n) == expected
