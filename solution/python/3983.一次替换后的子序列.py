"""3983. 一次替换后的子序列"""


class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        pref = [m] * (n + 1)
        pref[0] = -1
        j = 0
        for i, ch in enumerate(s):
            while j < m and t[j] != ch:
                j += 1
            if j < m:
                pref[i + 1] = j
                j += 1
            else:
                break

        if pref[n] < m:
            return True

        suff = [-1] * (n + 1)
        suff[n] = m
        j = m - 1
        for i in range(n - 1, -1, -1):
            ch = s[i]
            while j >= 0 and t[j] != ch:
                j -= 1
            if j >= 0:
                suff[i] = j
                j -= 1
            else:
                break

        for i in range(n):
            if pref[i] + 1 < suff[i + 1]:
                return True
        return False


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("cat", "chat", True),
        ("plane", "apple", False),
        ("axc", "abc", True),
        ("a", "b", True),
    ]
    for idx, (s, t, expected) in enumerate(test_cases):
        result = sol.canMakeSubsequence(s, t)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
