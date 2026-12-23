"""3746. 等量移除后的字符串最小长度"""


class Solution:
    def minLengthAfterRemovals(self, s: str) -> int:
        return abs(s.count("a") - s.count("b"))


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("aabbab", 0),
        ("aaaa", 4),
        ("aaabb", 1),
    ]
    for i, (s, expected) in enumerate(test_cases):
        result = sol.minLengthAfterRemovals(s)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
