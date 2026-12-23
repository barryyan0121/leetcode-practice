"""2719. 统计整数数目"""

from functools import lru_cache


class Solution:
    def count(self, num1: str, num2: str, min_sum: int, max_sum: int) -> int:
        mod = 10**9 + 7

        def calc(high: str) -> int:
            n = len(high)

            @lru_cache(maxsize=None)
            def dfs(i: int, s: int, is_limit: bool) -> int:
                if s > max_sum:
                    return 0
                if i == n:
                    return 1 if s >= min_sum else 0
                up = int(high[i]) if is_limit else 9
                res = 0
                for d in range(up + 1):
                    res = (res + dfs(i + 1, s + d, is_limit and d == up)) % mod
                return res

            return dfs(0, 0, True)

        ans = (calc(num2) - calc(num1)) % mod
        s1 = sum(int(c) for c in num1)
        if min_sum <= s1 <= max_sum:
            ans = (ans + 1) % mod
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ("1", "12", 1, 8, 11),
        ("1", "5", 1, 5, 5),
    ]
    for idx, (num1, num2, min_sum, max_sum, expected) in enumerate(test_cases):
        result = solution.count(num1, num2, min_sum, max_sum)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
