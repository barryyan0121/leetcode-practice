"""2706. 购买两块巧克力"""


class Solution:
    def buyChoco(self, prices: list[int], money: int) -> int:
        prices.sort()
        cost = prices[0] + prices[1]
        return money - cost if cost <= money else money


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([1, 2, 2], 3, 0),
        ([3, 2, 3], 3, 3),
    ]
    for idx, (prices, money, expected) in enumerate(test_cases):
        result = solution.buyChoco(prices[:], money)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
