"""2785. 将字符串中的元音字母排序"""


class Solution:
    def sortVowels(self, s: str) -> str:
        vowel_set = set("aeiouAEIOU")
        vowels = sorted(ch for ch in s if ch in vowel_set)
        it = iter(vowels)
        return "".join(next(it) if ch in vowel_set else ch for ch in s)


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ("lEetcOde", "lEOtcede"),
        ("lYmpH", "lYmpH"),
    ]
    for idx, (s, expected) in enumerate(test_cases):
        result = solution.sortVowels(s)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
