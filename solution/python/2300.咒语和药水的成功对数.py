"""2300. 咒语和药水的成功对数"""

from bisect import bisect_left


class Solution:
    def successfulPairs(
        self, spells: list[int], potions: list[int], success: int
    ) -> list[int]:
        potions.sort()
        m = len(potions)
        return [m - bisect_left(potions, (success + s - 1) // s) for s in spells]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([5, 1, 3], [1, 2, 3, 4, 5], 7, [4, 0, 3]),
        ([3, 1, 2], [8, 5, 8], 16, [2, 0, 2]),
    ]
    for i, (spells, potions, success, expected) in enumerate(test_cases):
        result = sol.successfulPairs(spells, potions[:], success)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
