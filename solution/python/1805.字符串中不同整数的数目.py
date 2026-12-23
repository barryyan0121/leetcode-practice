"""1805. 字符串中不同整数的数目"""

import re


class Solution:
    def numDifferentIntegers(self, word: str) -> int:
        return len({int(num) for num in re.findall(r"\d+", word)})


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("a123bc34d8ef34", 3),
        ("leet1234code234", 2),
        ("a1b01c001", 1),
    ]
    for i, (word, expected) in enumerate(test_cases):
        result = sol.numDifferentIntegers(word)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
