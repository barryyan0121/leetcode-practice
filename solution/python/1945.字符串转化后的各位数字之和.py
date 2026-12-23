"""1945. 字符串转化后的各位数字之和"""


class Solution:
    def getLucky(self, s: str, k: int) -> int:
        digits = "".join(str(ord(ch) - ord("a") + 1) for ch in s)
        for _ in range(k):
            digits = str(sum(int(c) for c in digits))
        return int(digits)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("iiii", 1, 36),
        ("leetcode", 2, 6),
        ("zbax", 2, 8),
    ]
    for i, (s, k, expected) in enumerate(test_cases):
        result = sol.getLucky(s, k)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
