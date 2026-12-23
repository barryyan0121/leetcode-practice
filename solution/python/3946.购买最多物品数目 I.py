"""3946. 购买最多物品数目 I"""

from typing import List


class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        max_f = max(f for f, _ in items)
        cnt_f = [0] * (max_f + 1)
        min_price = 10**18
        for f, p in items:
            cnt_f[f] += 1
            if p < min_price:
                min_price = p

        mult_f = [0] * (max_f + 1)
        for f in range(1, max_f + 1):
            if cnt_f[f]:
                s = 0
                for m in range(f, max_f + 1, f):
                    s += cnt_f[m]
                mult_f[f] = s

        dp = [0] * (budget + 1)
        for f, p in items:
            if p > budget:
                continue
            val = mult_f[f]
            for c in range(budget, p - 1, -1):
                nv = dp[c - p] + val
                if nv > dp[c]:
                    dp[c] = nv

        ans = 0
        for c in range(budget + 1):
            total = dp[c] + (budget - c) // min_price
            if total > ans:
                ans = total
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[6, 2], [2, 6], [3, 4]], 9, 4),
        ([[2, 4], [3, 2], [4, 1], [6, 4], [12, 4]], 8, 10),
    ]
    for idx, (items, budget, expected) in enumerate(test_cases):
        result = sol.maximumSaleItems(items, budget)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
