"""3704. 统计和为N的无零数对"""


class Solution:
    def countNoZeroPairs(self, n: int) -> int:
        digits = [int(c) for c in reversed(str(n))] + [0]
        # dp[carry][aliveA][aliveB]
        dp = [[[0, 0], [0, 0]] for _ in range(2)]
        dp[0][1][1] = 1

        for target in digits:
            ndp = [[[0, 0], [0, 0]] for _ in range(2)]
            for carry in range(2):
                for alive_a in range(2):
                    for alive_b in range(2):
                        ways = dp[carry][alive_a][alive_b]
                        if ways == 0:
                            continue
                        a_choices = (
                            [(d, na) for d in range(1, 10) for na in (0, 1)]
                            if alive_a
                            else [(0, 0)]
                        )
                        b_choices = (
                            [(d, nb) for d in range(1, 10) for nb in (0, 1)]
                            if alive_b
                            else [(0, 0)]
                        )
                        for da, na in a_choices:
                            for db, nb in b_choices:
                                s = da + db + carry
                                if s % 10 == target:
                                    ndp[s // 10][na][nb] += ways
            dp = ndp

        return dp[0][0][0]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (2, 1),
        (3, 2),
        (11, 8),
        (10, 9),
    ]
    for i, (n, expected) in enumerate(test_cases):
        result = sol.countNoZeroPairs(n)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
