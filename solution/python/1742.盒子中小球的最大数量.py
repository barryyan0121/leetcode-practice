"""1742. 盒子中小球的最大数量"""

from collections import Counter


class Solution:
    def countBalls(self, lowLimit: int, highLimit: int) -> int:
        cnt: Counter[int] = Counter()
        for x in range(lowLimit, highLimit + 1):
            s = 0
            while x:
                s += x % 10
                x //= 10
            cnt[s] += 1
        return max(cnt.values())


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (1, 10, 2),
        (5, 15, 2),
        (19, 28, 2),
    ]
    for i, (low, high, expected) in enumerate(test_cases):
        result = sol.countBalls(low, high)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
