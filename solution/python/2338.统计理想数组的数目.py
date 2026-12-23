"""2338. 统计理想数组的数目"""

from math import comb


class Solution:
    def idealArrays(self, n: int, maxValue: int) -> int:
        mod = 10**9 + 7
        spf = list(range(maxValue + 1))
        for i in range(2, int(maxValue**0.5) + 1):
            if spf[i] == i:
                for j in range(i * i, maxValue + 1, i):
                    if spf[j] == j:
                        spf[j] = i

        # Precompute C(n - 1 + e, e) % mod for e up to 14 (2^14 > 10^4)
        c_val = [comb(n - 1 + e, e) % mod for e in range(15)]

        ans = 0
        for v in range(1, maxValue + 1):
            ways = 1
            x = v
            while x > 1:
                p = spf[x]
                e = 0
                while x % p == 0:
                    x //= p
                    e += 1
                ways = (ways * c_val[e]) % mod
            ans = (ans + ways) % mod
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (2, 5, 10),
        (5, 3, 11),
    ]
    for i, (n, max_val, expected) in enumerate(test_cases):
        result = sol.idealArrays(n, max_val)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
