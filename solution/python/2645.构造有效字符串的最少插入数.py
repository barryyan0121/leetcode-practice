"""2645. 构造有效字符串的最少插入数"""


class Solution:
    def addMinimum(self, word: str) -> int:
        groups = 1
        for i in range(1, len(word)):
            if word[i] <= word[i - 1]:
                groups += 1
        return groups * 3 - len(word)


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ("b", 2),
        ("aaa", 6),
        ("abc", 0),
    ]
    for idx, (word, expected) in enumerate(test_cases):
        result = solution.addMinimum(word)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
