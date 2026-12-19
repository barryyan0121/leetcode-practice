"""1657. 确定两个字符串是否接近"""

from collections import Counter


class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        if len(word1) != len(word2):
            return False
        c1, c2 = Counter(word1), Counter(word2)
        return set(c1.keys()) == set(c2.keys()) and sorted(c1.values()) == sorted(
            c2.values()
        )


if __name__ == "__main__":
    test_cases = [
        (("abc", "bca"), True),
        (("a", "aa"), False),
        (("cabbba", "abbccc"), True),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().closeStrings(*args) == expected
