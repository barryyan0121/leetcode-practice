"""2788. 按分隔符拆分字符串"""


class Solution:
    def splitWordsBySeparator(self, words: list[str], separator: str) -> list[str]:
        return [part for w in words for part in w.split(separator) if part]


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (
            ["one.two.three", "four.five", "six"],
            ".",
            ["one", "two", "three", "four", "five", "six"],
        ),
        (["$easy$", "$problem$"], "$", ["easy", "problem"]),
        (["|||"], "|", []),
    ]
    for idx, (words, separator, expected) in enumerate(test_cases):
        result = solution.splitWordsBySeparator(words, separator)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
