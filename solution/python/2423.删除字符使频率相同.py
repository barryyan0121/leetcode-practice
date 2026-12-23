"""2423. 删除字符使频率相同"""

from collections import Counter


class Solution:
    def equalFrequency(self, word: str) -> bool:
        cnt = Counter(word)
        for ch in list(cnt):
            cnt[ch] -= 1
            vals = {v for v in cnt.values() if v > 0}
            if len(vals) == 1:
                return True
            cnt[ch] += 1
        return False


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("abcc", True),
        ("aazz", False),
        ("bac", True),
    ]
    for i, (word, expected) in enumerate(test_cases):
        result = sol.equalFrequency(word)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
