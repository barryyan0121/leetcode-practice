"""2744. 最大字符串配对数目"""


class Solution:
    def maximumNumberOfStringPairs(self, words: list[str]) -> int:
        seen: set[str] = set()
        ans = 0
        for w in words:
            if w[::-1] in seen:
                ans += 1
            seen.add(w)
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (["cd", "ac", "dc", "ca", "zz"], 2),
        (["ab", "ba", "cc"], 1),
        (["aa", "ab"], 0),
    ]
    for idx, (words, expected) in enumerate(test_cases):
        result = solution.maximumNumberOfStringPairs(words)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
