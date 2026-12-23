"""3675. 转换字符串的最小操作次数"""


class Solution:
    def minOperations(self, s: str) -> int:
        return max((ord("a") - ord(c)) % 26 for c in s)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("yz", 2),
        ("a", 0),
        ("b", 25),
    ]
    for i, (s, expected) in enumerate(test_cases):
        result = sol.minOperations(s)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
