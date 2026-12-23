"""2185. 统计包含给定前缀的字符串"""


class Solution:
    def prefixCount(self, words: list[str], pref: str) -> int:
        return sum(1 for w in words if w.startswith(pref))


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (["pay", "attention", "practice", "attend"], "at", 2),
        (["leetcode", "win", "loops", "success"], "code", 0),
    ]
    for i, (words, pref, expected) in enumerate(test_cases):
        result = sol.prefixCount(words, pref)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
