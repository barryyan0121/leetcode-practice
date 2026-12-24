"""3966. 统计范围内的好整数"""

from functools import cache


class Solution:
    def goodIntegers(self, l: int, r: int, k: int) -> int:
        def count(limit_num: int) -> int:
            digits = [int(c) for c in str(limit_num)]
            n = len(digits)

            @cache
            def dfs(idx: int, prev: int, tight: bool, started: bool) -> int:
                if idx == n:
                    return 1 if started else 0
                upper = digits[idx] if tight else 9
                total = 0
                for d in range(upper + 1):
                    if not started:
                        if d == 0:
                            total += dfs(idx + 1, 0, tight and d == upper, False)
                        else:
                            total += dfs(idx + 1, d, tight and d == upper, True)
                    elif abs(d - prev) <= k:
                        total += dfs(idx + 1, d, tight and d == upper, True)
                return total

            return dfs(0, 0, True, False)

        return count(r) - count(l - 1)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (10, 15, 1, 3),
        (201, 204, 2, 2),
        (10, 99, 0, 9),
    ]
    for idx, (l, r, k, expected) in enumerate(test_cases):
        result = sol.goodIntegers(l, r, k)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
