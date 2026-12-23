"""2027. 转换字符串的最少操作次数"""


class Solution:
    def minimumMoves(self, s: str) -> int:
        ans = 0
        i = 0
        n = len(s)
        while i < n:
            if s[i] == "X":
                ans += 1
                i += 3
            else:
                i += 1
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("XXX", 1),
        ("XXOX", 2),
        ("OOOO", 0),
    ]
    for i, (s, expected) in enumerate(test_cases):
        result = sol.minimumMoves(s)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
