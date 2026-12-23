"""3775. 反转元音数相同的单词"""


class Solution:
    def reverseWords(self, s: str) -> str:
        vowels = set("aeiou")
        words = s.split(" ")
        target = sum(1 for ch in words[0] if ch in vowels)
        for i in range(1, len(words)):
            if sum(1 for ch in words[i] if ch in vowels) == target:
                words[i] = words[i][::-1]
        return " ".join(words)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("cat and mice", "cat dna mice"),
        ("book is nice", "book is ecin"),
        ("banana healthy", "banana healthy"),
    ]
    for idx, (s, expected) in enumerate(test_cases):
        result = sol.reverseWords(s)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
