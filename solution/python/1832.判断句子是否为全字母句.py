"""1832. 判断句子是否为全字母句"""


class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        return len(set(sentence)) == 26


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("thequickbrownfoxjumpsoverthelazydog", True),
        ("leetcode", False),
    ]
    for i, (sentence, expected) in enumerate(test_cases):
        result = sol.checkIfPangram(sentence)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
