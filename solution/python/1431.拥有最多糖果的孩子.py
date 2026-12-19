"""1431. 拥有最多糖果的孩子"""


class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        max_candies = max(candies)
        return [c + extraCandies >= max_candies for c in candies]


if __name__ == "__main__":
    test_cases = [
        (([2, 3, 5, 1, 3], 3), [True, True, True, False, True]),
        (([4, 2, 1, 1, 2], 1), [True, False, False, False, False]),
        (([12, 1, 12], 10), [True, False, True]),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().kidsWithCandies(*args) == expected
