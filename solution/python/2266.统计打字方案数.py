"""2266. 统计打字方案数"""


class Solution:
    def countTexts(self, pressedKeys: str) -> int:
        mod = 10**9 + 7
        n = len(pressedKeys)
        dp = [0] * (n + 1)
        dp[0] = 1
        for i in range(1, n + 1):
            ch = pressedKeys[i - 1]
            max_len = 4 if ch in ("7", "9") else 3
            total = 0
            for k in range(1, max_len + 1):
                if i - k >= 0 and pressedKeys[i - k] == ch:
                    total += dp[i - k]
                else:
                    break
            dp[i] = total % mod
        return dp[n]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("22233", 8),
        ("222222222222222222222222222222222222", 82876089),
    ]
    for i, (keys, expected) in enumerate(test_cases):
        result = sol.countTexts(keys)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
