"""1626. 无矛盾的最佳球队"""


class Solution:
    def bestTeamScore(self, scores: list[int], ages: list[int]) -> int:
        players = sorted(zip(ages, scores))
        n = len(players)
        dp = [0] * n
        for i in range(n):
            score_i = players[i][1]
            dp[i] = score_i
            for j in range(i):
                if players[j][1] <= score_i:
                    dp[i] = max(dp[i], dp[j] + score_i)
        return max(dp)


if __name__ == "__main__":
    test_cases = [
        (([1, 3, 5, 10, 15], [1, 2, 3, 4, 5]), 34),
        (([4, 5, 6, 5], [2, 1, 2, 1]), 16),
        (([1, 2, 3, 5], [8, 9, 10, 1]), 6),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().bestTeamScore(*args) == expected
