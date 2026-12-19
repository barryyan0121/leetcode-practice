"""1456. 定长子串中元音的最大数目"""


class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = set("aeiou")
        cur = sum(1 for ch in s[:k] if ch in vowels)
        best = cur
        for i in range(k, len(s)):
            if s[i] in vowels:
                cur += 1
            if s[i - k] in vowels:
                cur -= 1
            if cur > best:
                best = cur
        return best


if __name__ == "__main__":
    test_cases = [
        (("abciiidef", 3), 3),
        (("aeiou", 2), 2),
        (("leetcode", 3), 2),
        (("rhythms", 4), 0),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().maxVowels(*args) == expected
