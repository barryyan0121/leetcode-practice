"""2287. 重排字符形成目标字符串"""

from collections import Counter


class Solution:
    def rearrangeCharacters(self, s: str, target: str) -> int:
        cs = Counter(s)
        ct = Counter(target)
        return min(cs[ch] // cnt for ch, cnt in ct.items())


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("ilovecodingonleetcode", "code", 2),
        ("abcba", "abc", 1),
        ("abbaccaddaeea", "aaaaa", 1),
    ]
    for i, (s, target, expected) in enumerate(test_cases):
        result = sol.rearrangeCharacters(s, target)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
