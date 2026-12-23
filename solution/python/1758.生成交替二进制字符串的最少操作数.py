"""1758. 生成交替二进制字符串的最少操作数"""


class Solution:
    def minOperations(self, s: str) -> int:
        diff0 = sum(int(ch) != (i & 1) for i, ch in enumerate(s))
        return min(diff0, len(s) - diff0)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("0100", 1),
        ("10", 0),
        ("1111", 2),
    ]
    for i, (s, expected) in enumerate(test_cases):
        result = sol.minOperations(s)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
