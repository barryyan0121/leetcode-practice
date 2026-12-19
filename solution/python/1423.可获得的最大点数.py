"""1423. 可获得的最大点数"""


class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        n = len(cardPoints)
        total = sum(cardPoints)
        if k == n:
            return total

        window = n - k
        cur = sum(cardPoints[:window])
        min_sub = cur
        for i in range(window, n):
            cur += cardPoints[i] - cardPoints[i - window]
            if cur < min_sub:
                min_sub = cur
        return total - min_sub


if __name__ == "__main__":
    test_cases = [
        (([1, 2, 3, 4, 5, 6, 1], 3), 12),
        (([2, 2, 2], 2), 4),
        (([9, 7, 7, 9, 7, 7, 9], 7), 55),
        (([1, 1000, 1], 1), 1),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().maxScore(*args) == expected
