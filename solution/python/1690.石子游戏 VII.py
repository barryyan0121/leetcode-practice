"""1690. 石子游戏 VII"""


class Solution:
    def stoneGameVII(self, stones: list[int]) -> int:
        n = len(stones)
        prefix = [0] * (n + 1)
        for i, v in enumerate(stones):
            prefix[i + 1] = prefix[i] + v

        dp = [0] * n
        for i in range(n - 2, -1, -1):
            for j in range(i + 1, n):
                remove_left = prefix[j + 1] - prefix[i + 1] - dp[j]
                remove_right = prefix[j] - prefix[i] - dp[j - 1]
                dp[j] = remove_left if remove_left > remove_right else remove_right
        return dp[n - 1]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([5, 3, 1, 4, 2], 6),
        ([7, 90, 5, 1, 100, 10, 10, 2], 122),
    ]
    for i, (stones, expected) in enumerate(test_cases):
        result = sol.stoneGameVII(stones)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
