"""2451. 差值数组不同的字符串"""

from collections import defaultdict


class Solution:
    def oddString(self, words: list[str]) -> str:
        groups: dict[tuple[int, ...], list[str]] = defaultdict(list)
        for w in words:
            diff = tuple(ord(w[i + 1]) - ord(w[i]) for i in range(len(w) - 1))
            groups[diff].append(w)
        for ws in groups.values():
            if len(ws) == 1:
                return ws[0]
        return ""


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (["adc", "wzy", "abc"], "abc"),
        (["aaa", "bob", "ccc", "ddd"], "bob"),
    ]
    for i, (words, expected) in enumerate(test_cases):
        result = sol.oddString(words)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
