"""3722. 反转后字典序最小的字符串"""


class Solution:
    def lexSmallest(self, s: str) -> str:
        n = len(s)
        ans = s
        for k in range(1, n + 1):
            cand1 = s[:k][::-1] + s[k:]
            if cand1 < ans:
                ans = cand1
            cand2 = s[: n - k] + s[n - k :][::-1]
            if cand2 < ans:
                ans = cand2
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("dcab", "acdb"),
        ("abba", "aabb"),
        ("zxy", "xzy"),
    ]
    for i, (s, expected) in enumerate(test_cases):
        result = sol.lexSmallest(s)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
