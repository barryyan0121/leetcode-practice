"""1704. 判断字符串的两半是否相似"""


class Solution:
    def halvesAreAlike(self, s: str) -> bool:
        vowels = set("aeiouAEIOU")
        mid = len(s) // 2
        return sum(c in vowels for c in s[:mid]) == sum(c in vowels for c in s[mid:])


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("book", True),
        ("textbook", False),
        ("MerryChristmas", False),
        ("AbCdEfGh", True),
    ]
    for i, (s, expected) in enumerate(test_cases):
        result = sol.halvesAreAlike(s)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
