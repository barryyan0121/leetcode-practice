"""1624. 两个相同字符之间的最长子字符串"""


class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        first_idx: dict[str, int] = {}
        best = -1
        for i, ch in enumerate(s):
            if ch in first_idx:
                best = max(best, i - first_idx[ch] - 1)
            else:
                first_idx[ch] = i
        return best


if __name__ == "__main__":
    test_cases = [
        ("aa", 0),
        ("abca", 2),
        ("cbzxy", -1),
        ("cabbac", 4),
    ]
    for _, (s, expected) in enumerate(test_cases):
        assert Solution().maxLengthBetweenEqualCharacters(s) == expected
