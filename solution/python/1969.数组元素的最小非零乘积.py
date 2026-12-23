"""1969. 数组元素的最小非零乘积"""


class Solution:
    def minNonZeroProduct(self, p: int) -> int:
        mod = 10**9 + 7
        max_val = (1 << p) - 1
        return (max_val % mod) * pow((max_val - 1) % mod, (1 << (p - 1)) - 1, mod) % mod


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (1, 1),
        (2, 6),
        (3, 1512),
    ]
    for i, (p, expected) in enumerate(test_cases):
        result = sol.minNonZeroProduct(p)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
