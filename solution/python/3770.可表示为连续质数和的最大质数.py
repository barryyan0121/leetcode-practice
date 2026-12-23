"""3770. 可表示为连续质数和的最大质数"""

from math import isqrt


class Solution:
    def largestPrime(self, n: int) -> int:
        if n < 2:
            return 0

        is_prime = bytearray([1]) * (n + 1)
        is_prime[0] = is_prime[1] = 0
        for i in range(2, isqrt(n) + 1):
            if is_prime[i]:
                is_prime[i * i : n + 1 : i] = bytearray(
                    len(range(i * i, n + 1, i))
                )

        ans = 0
        prefix = 0
        for p in range(2, n + 1):
            if is_prime[p]:
                prefix += p
                if prefix > n:
                    break
                if is_prime[prefix]:
                    ans = prefix
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (20, 17),
        (2, 2),
        (1, 0),
        (5, 5),
        (50, 41),
    ]
    for idx, (n, expected) in enumerate(test_cases):
        result = sol.largestPrime(n)
        assert result == expected, f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
