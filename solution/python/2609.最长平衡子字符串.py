"""2609. 最长平衡子字符串"""


class Solution:
    def findTheLongestBalancedSubstring(self, s: str) -> int:
        ans = 0
        zeros = ones = 0
        for i, ch in enumerate(s):
            if ch == "0":
                if i > 0 and s[i - 1] == "1":
                    zeros = 0
                    ones = 0
                zeros += 1
            else:
                ones += 1
                ans = max(ans, 2 * min(zeros, ones))
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ("01000111", 6),
        ("00111", 4),
        ("111", 0),
    ]
    for idx, (s, expected) in enumerate(test_cases):
        result = solution.findTheLongestBalancedSubstring(s)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
