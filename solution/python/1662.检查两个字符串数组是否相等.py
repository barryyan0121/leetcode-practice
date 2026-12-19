"""1662. 检查两个字符串数组是否相等"""


class Solution:
    def arrayStringsAreEqual(self, word1: list[str], word2: list[str]) -> bool:
        return "".join(word1) == "".join(word2)


if __name__ == "__main__":
    test_cases = [
        ((["ab", "c"], ["a", "bc"]), True),
        ((["a", "cb"], ["ab", "c"]), False),
        ((["abc", "d", "defg"], ["abcddefg"]), True),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().arrayStringsAreEqual(*args) == expected
