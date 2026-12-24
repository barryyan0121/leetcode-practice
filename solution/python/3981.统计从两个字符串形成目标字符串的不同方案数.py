"""3981. 统计从两个字符串形成目标字符串的不同方案数"""


class Solution:
    def interleaveCharacters(self, word1: str, word2: str, target: str) -> int:
        mod = 10**9 + 7
        n1 = len(word1)
        n2 = len(word2)
        dp = [[0] * (n2 + 1) for _ in range(n1 + 1)]
        dp[0][0] = 1

        for ch in target:
            ndp = [[0] * (n2 + 1) for _ in range(n1 + 1)]
            # From word1: for each j, prefix sum over i
            for j in range(n2 + 1):
                pref = 0
                for i in range(n1):
                    pref = (pref + dp[i][j]) % mod
                    if word1[i] == ch:
                        ndp[i + 1][j] = (ndp[i + 1][j] + pref) % mod
            # From word2: for each i, prefix sum over j
            for i in range(n1 + 1):
                pref = 0
                row_dp = dp[i]
                row_ndp = ndp[i]
                for j in range(n2):
                    pref = (pref + row_dp[j]) % mod
                    if word2[j] == ch:
                        row_ndp[j + 1] = (row_ndp[j + 1] + pref) % mod
            dp = ndp

        ans = 0
        for i in range(1, n1 + 1):
            for j in range(1, n2 + 1):
                ans = (ans + dp[i][j]) % mod
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("abc", "bac", "abc", 5),
        ("cd", "cd", "ccd", 4),
        ("xy", "xy", "xyxy", 2),
        ("ab", "cde", "ace", 1),
    ]
    for idx, (w1, w2, target, expected) in enumerate(test_cases):
        result = sol.interleaveCharacters(w1, w2, target)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
