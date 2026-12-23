"""3652. 按策略买卖股票的最佳时机"""


class Solution:
    def maxProfit(self, prices: list[int], strategy: list[int], k: int) -> int:
        n = len(prices)
        half = k // 2
        base = sum(p * s for p, s in zip(prices, strategy))

        pref_orig = [0] * (n + 1)
        pref_price = [0] * (n + 1)
        for i, (p, s) in enumerate(zip(prices, strategy)):
            pref_orig[i + 1] = pref_orig[i] + p * s
            pref_price[i + 1] = pref_price[i] + p

        best = base
        for l in range(n - k + 1):
            r = l + k
            orig_seg = pref_orig[r] - pref_orig[l]
            new_seg = pref_price[r] - pref_price[l + half]
            cand = base - orig_seg + new_seg
            if cand > best:
                best = cand
        return best


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([4, 2, 8], [-1, 0, 1], 2, 10),
        ([5, 4, 3], [1, 1, 0], 2, 9),
    ]
    for idx, (prices, strategy, k, expected) in enumerate(test_cases):
        result = solution.maxProfit(prices, strategy, k)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
