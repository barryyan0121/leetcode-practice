"""3666. 使二进制字符串全为1的最少操作次数"""


class Solution:
    def minOperations(self, s: str, k: int) -> int:
        n = len(s)
        z = s.count("0")
        if z == 0:
            return 0
        if k == n:
            return 1 if z == n else -1

        def ceil_div(a: int, b: int) -> int:
            return (a + b - 1) // b

        ans = float("inf")
        # Odd m: requires m * k ≡ z (mod 2) => k ≡ z (mod 2)
        if k % 2 == z % 2:
            m = max(ceil_div(z, k), ceil_div(n - z, n - k))
            if m % 2 == 0:
                m += 1
            ans = min(ans, m)

        # Even m: requires z even
        if z % 2 == 0:
            m = max(ceil_div(z, k), ceil_div(z, n - k))
            if m % 2 == 1:
                m += 1
            ans = min(ans, m)

        return -1 if ans == float("inf") else int(ans)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("110", 1, 1),
        ("0101", 3, 2),
        ("101", 2, -1),
        ("1111", 2, 0),
        ("000", 3, 1),
    ]
    for i, (s, k, expected) in enumerate(test_cases):
        result = sol.minOperations(s, k)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
