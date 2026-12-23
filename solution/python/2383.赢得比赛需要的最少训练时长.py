"""2383. 赢得比赛需要的最少训练时长"""


class Solution:
    def minNumberOfHours(
        self,
        initialEnergy: int,
        initialExperience: int,
        energy: list[int],
        experience: list[int],
    ) -> int:
        ans = max(0, sum(energy) + 1 - initialEnergy)
        exp = initialExperience
        for e in experience:
            if exp <= e:
                need = e + 1 - exp
                ans += need
                exp += need
            exp += e
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (5, 3, [1, 4, 3, 2], [2, 6, 3, 1], 8),
        (2, 4, [1], [3], 0),
    ]
    for i, (ie, ix, en, ex, expected) in enumerate(test_cases):
        result = sol.minNumberOfHours(ie, ix, en, ex)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
