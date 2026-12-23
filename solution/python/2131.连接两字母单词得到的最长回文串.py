"""2131. 连接两字母单词得到的最长回文串"""

from collections import Counter


class Solution:
    def longestPalindrome(self, words: list[str]) -> int:
        cnt = Counter(words)
        ans = 0
        has_center = False
        for w, c in cnt.items():
            rev = w[::-1]
            if w == rev:
                ans += (c // 2) * 4
                if c % 2 == 1:
                    has_center = True
            elif w < rev:
                ans += min(c, cnt[rev]) * 4
        if has_center:
            ans += 2
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (["lc", "cl", "gg"], 6),
        (["ab", "ty", "yt", "lc", "cl", "ab"], 8),
        (["cc", "ll", "xx"], 2),
    ]
    for i, (words, expected) in enumerate(test_cases):
        result = sol.longestPalindrome(words)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
