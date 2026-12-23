"""1750. 删除字符串两端相同字符后的最短长度"""


class Solution:
    def minimumLength(self, s: str) -> int:
        left, right = 0, len(s) - 1
        while left < right and s[left] == s[right]:
            ch = s[left]
            while left <= right and s[left] == ch:
                left += 1
            while left <= right and s[right] == ch:
                right -= 1
        return right - left + 1


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("ca", 2),
        ("cabaabac", 0),
        ("aabccabba", 3),
    ]
    for i, (s, expected) in enumerate(test_cases):
        result = sol.minimumLength(s)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
