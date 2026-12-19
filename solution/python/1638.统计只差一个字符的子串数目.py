"""1638. 统计只差一个字符的子串数目"""


class Solution:
    def countSubstrings(self, s: str, t: str) -> int:
        m, n = len(s), len(t)
        ans = 0
        for i in range(m):
            for j in range(n):
                if s[i] != t[j]:
                    left = 1
                    while (
                        i - left >= 0 and j - left >= 0 and s[i - left] == t[j - left]
                    ):
                        left += 1
                    right = 1
                    while (
                        i + right < m and j + right < n and s[i + right] == t[j + right]
                    ):
                        right += 1
                    ans += left * right
        return ans


if __name__ == "__main__":
    test_cases = [
        (("aba", "baba"), 6),
        (("ab", "bb"), 3),
        (("a", "a"), 0),
        (("abe", "bbc"), 10),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().countSubstrings(*args) == expected
