"""1475. 商品折扣后的最终价格"""


class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        res = list(prices)
        stack: list[int] = []
        for i, price in enumerate(prices):
            while stack and prices[stack[-1]] >= price:
                idx = stack.pop()
                res[idx] -= price
            stack.append(i)
        return res


if __name__ == "__main__":
    test_cases = [
        ([8, 4, 6, 2, 3], [4, 2, 4, 2, 3]),
        ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
        ([10, 1, 1, 6], [9, 0, 1, 6]),
    ]
    for _, (prices, expected) in enumerate(test_cases):
        assert Solution().finalPrices(prices) == expected
