"""2085. 统计出现过一次的公共字符串"""

from collections import Counter


class Solution:
    def countWords(self, words1: list[str], words2: list[str]) -> int:
        c1, c2 = Counter(words1), Counter(words2)
        return sum(1 for w, v in c1.items() if v == 1 and c2[w] == 1)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (["leetcode", "is", "amazing", "as", "is"], ["amazing", "leetcode", "is"], 2),
        (["b", "bb", "bbb"], ["a", "aa", "aaa"], 0),
        (["a", "ab"], ["a", "a", "a", "ab"], 1),
    ]
    for i, (w1, w2, expected) in enumerate(test_cases):
        result = sol.countWords(w1, w2)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
