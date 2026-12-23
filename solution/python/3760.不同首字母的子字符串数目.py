"""3760. 不同首字母的子字符串数目"""


class Solution:
    def maxDistinct(self, s: str) -> int:
        return len(set(s))


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("abab", 2),
        ("abcd", 4),
        ("aaaa", 1),
    ]
    for i, (s, expected) in enumerate(test_cases):
        result = sol.maxDistinct(s)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
