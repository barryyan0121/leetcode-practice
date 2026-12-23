"""2586. 统计范围内的元音字符串数"""


class Solution:
    def vowelStrings(self, words: list[str], left: int, right: int) -> int:
        vowels = set("aeiou")
        return sum(
            1
            for i in range(left, right + 1)
            if words[i][0] in vowels and words[i][-1] in vowels
        )


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (["are", "amy", "u"], 0, 2, 2),
        (["hey", "aeo", "mu", "ooo", "artro"], 1, 4, 3),
    ]
    for idx, (words, left, right, expected) in enumerate(test_cases):
        result = solution.vowelStrings(words, left, right)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
