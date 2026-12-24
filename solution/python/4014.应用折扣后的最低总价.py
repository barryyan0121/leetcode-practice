"""4014. 应用折扣后的最低总价"""


class Solution:
    def minPrice(self, prices: list[int], discounts: list[int]) -> float:
        prices.sort(reverse=True)
        discounts.sort(reverse=True)
        total = 0.0
        k = min(len(prices), len(discounts))
        for i in range(k):
            total += prices[i] * (100 - discounts[i]) / 100.0
        for i in range(k, len(prices)):
            total += prices[i]
        return total


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([10, 30, 21], [50, 60], 32.5),
        ([100, 70], [10, 40, 50], 92.0),
        ([7, 3, 9], [100, 100], 3.0),
    ]
    for idx, (prices, discounts, expected) in enumerate(test_cases):
        result = sol.minPrice(prices[:], discounts[:])
        assert (
            abs(result - expected) < 1e-5
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
