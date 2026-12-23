"""3753. 范围内总波动值II"""

from functools import lru_cache


class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:
        def solve(limit: int) -> int:
            if limit < 100:
                return 0
            digits = [int(c) for c in str(limit)]
            n = len(digits)

            @lru_cache(maxsize=None)
            def dp(
                pos: int, prev2: int, prev1: int, started: bool, tight: bool
            ) -> tuple[int, int]:
                if pos == n:
                    return (1, 0) if started else (0, 0)
                upper = digits[pos] if tight else 9
                total_cnt = 0
                total_wave = 0
                for d in range(upper + 1):
                    ntight = tight and (d == upper)
                    if not started and d == 0:
                        c, w = dp(pos + 1, -1, -1, False, ntight)
                        total_cnt += c
                        total_wave += w
                    else:
                        add = 0
                        if prev2 != -1 and prev1 != -1:
                            if (prev1 > prev2 and prev1 > d) or (
                                prev1 < prev2 and prev1 < d
                            ):
                                add = 1
                        c, w = dp(pos + 1, prev1, d, True, ntight)
                        total_cnt += c
                        total_wave += w + add * c
                return total_cnt, total_wave

            return dp(0, -1, -1, False, True)[1]

        return solve(num2) - solve(num1 - 1)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (120, 130, 3),
        (198, 202, 3),
        (4848, 4848, 2),
    ]
    for i, (num1, num2, expected) in enumerate(test_cases):
        result = sol.totalWaviness(num1, num2)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
