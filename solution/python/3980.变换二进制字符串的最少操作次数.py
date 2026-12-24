"""3980. 变换二进制字符串的最少操作次数"""


class Solution:
    def minOperations(self, s1: str, s2: str) -> int:
        n = len(s1)
        if n == 1:
            if s1 == s2:
                return 0
            return 1 if s1 == "0" else -1

        inf = 10**18

        def idx_cost(i: int, k: int) -> int:
            if k == 0:
                if s1[i] == "1" and s2[i] == "0":
                    return inf
                return 1 if (s1[i] == "0" and s2[i] == "1") else 0
            base = (1 if s1[i] == "0" else 0) + (1 if s2[i] == "1" else 0)
            return base if k == 1 else base + 1

        # dp[x] = min cost up to index i-1 where x in {0,1} is whether op2 applied on (i-1, i)
        dp0 = idx_cost(0, 0)
        dp1 = idx_cost(0, 1) + 1  # op2 on (0, 1)

        for i in range(1, n - 1):
            ndp0 = min(dp0 + idx_cost(i, 0), dp1 + idx_cost(i, 1))
            ndp1 = min(dp0 + idx_cost(i, 1), dp1 + idx_cost(i, 2)) + 1
            dp0, dp1 = ndp0, ndp1

        ans = min(dp0 + idx_cost(n - 1, 0), dp1 + idx_cost(n - 1, 1))
        return -1 if ans >= inf else ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("11", "00", 1),
        ("01", "10", 3),
        ("1", "0", -1),
        ("101", "000", 4),
    ]
    for idx, (s1, s2, expected) in enumerate(test_cases):
        result = sol.minOperations(s1, s2)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
