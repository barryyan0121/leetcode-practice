"""2575. 找出字符串的可整除数组"""


class Solution:
    def divisibilityArray(self, word: str, m: int) -> list[int]:
        ans: list[int] = []
        rem = 0
        for ch in word:
            rem = (rem * 10 + int(ch)) % m
            ans.append(1 if rem == 0 else 0)
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ("998244353", 3, [1, 1, 0, 0, 0, 1, 1, 0, 0]),
        ("1010", 10, [0, 1, 0, 1]),
    ]
    for idx, (word, m, expected) in enumerate(test_cases):
        result = solution.divisibilityArray(word, m)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
