"""2427. 公因子的数目"""

from math import gcd


class Solution:
    def commonFactors(self, a: int, b: int) -> int:
        g = gcd(a, b)
        return sum(1 for d in range(1, g + 1) if g % d == 0)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (12, 6, 4),
        (25, 30, 2),
    ]
    for i, (a, b, expected) in enumerate(test_cases):
        result = sol.commonFactors(a, b)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
