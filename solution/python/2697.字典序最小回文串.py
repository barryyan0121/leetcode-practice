"""2697. 字典序最小回文串"""


class Solution:
    def makeSmallestPalindrome(self, s: str) -> str:
        chars = list(s)
        i, j = 0, len(chars) - 1
        while i < j:
            if chars[i] != chars[j]:
                c = min(chars[i], chars[j])
                chars[i] = chars[j] = c
            i += 1
            j -= 1
        return "".join(chars)


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ("egcfe", "efcfe"),
        ("abcd", "abba"),
        ("seven", "neven"),
    ]
    for idx, (s, expected) in enumerate(test_cases):
        result = solution.makeSmallestPalindrome(s)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
