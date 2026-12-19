"""1668. 最大重复子字符串"""


class Solution:
    def maxRepeating(self, sequence: str, word: str) -> int:
        k = 0
        while word * (k + 1) in sequence:
            k += 1
        return k


if __name__ == "__main__":
    test_cases = [
        (("ababc", "ab"), 2),
        (("ababc", "ba"), 1),
        (("ababc", "ac"), 0),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().maxRepeating(*args) == expected
