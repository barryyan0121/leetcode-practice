"""1561. 你可以获得的最大硬币数目"""


class Solution:
    def maxCoins(self, piles: list[int]) -> int:
        piles.sort(reverse=True)
        n = len(piles) // 3
        return sum(piles[1 : 2 * n : 2])


if __name__ == "__main__":
    test_cases = [
        ([2, 4, 1, 2, 7, 8], 9),
        ([2, 4, 5], 4),
        ([9, 8, 7, 6, 5, 1, 2, 3, 4], 18),
    ]
    for _, (piles, expected) in enumerate(test_cases):
        assert Solution().maxCoins(list(piles)) == expected
