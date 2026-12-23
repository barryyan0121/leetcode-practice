"""3725. 统计每一行选择互质整数的方案数"""

from math import gcd


class Solution:
    def countCoprime(self, mat: list[list[int]]) -> int:
        mod = 10**9 + 7
        dp: dict[int, int] = {}
        for x in mat[0]:
            dp[x] = (dp.get(x, 0) + 1) % mod

        for row in mat[1:]:
            ndp: dict[int, int] = {}
            for g, ways in dp.items():
                for x in row:
                    ng = gcd(g, x)
                    ndp[ng] = (ndp.get(ng, 0) + ways) % mod
            dp = ndp

        return dp.get(1, 0)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[1, 2], [3, 4]], 3),
        ([[2, 2], [2, 2]], 0),
    ]
    for i, (mat, expected) in enumerate(test_cases):
        result = sol.countCoprime(mat)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
