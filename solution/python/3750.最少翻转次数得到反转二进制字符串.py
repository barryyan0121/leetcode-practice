"""3750. 最少翻转次数得到反转二进制字符串"""


class Solution:
    def minimumFlips(self, n: int) -> int:
        s = bin(n)[2:]
        m = len(s)
        return sum(s[i] != s[m - 1 - i] for i in range(m // 2)) * 2


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (7, 0),
        (10, 4),
    ]
    for i, (n, expected) in enumerate(test_cases):
        result = sol.minimumFlips(n)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
