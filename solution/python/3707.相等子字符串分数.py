"""3707. 相等子字符串分数"""


class Solution:
    def scoreBalance(self, s: str) -> bool:
        left = 0
        right = sum(ord(c) - ord("a") + 1 for c in s)
        for c in s[:-1]:
            val = ord(c) - ord("a") + 1
            left += val
            right -= val
            if left == right:
                return True
        return False


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("adcb", True),
        ("bace", False),
    ]
    for i, (s, expected) in enumerate(test_cases):
        result = sol.scoreBalance(s)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
