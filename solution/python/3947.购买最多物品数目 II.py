"""3947. 购买最多物品数目 II"""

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

        candidates: list[tuple[int, int]] = []
        limit_price = 2 * min_price
        for f, p in items:
            free = mult_f[f] - 1
            if free > 0 and p < limit_price:
                candidates.append((p, free))
        candidates.sort()

        ans = 0
        rem = budget
        for p, free in candidates:
            if rem < p:
                break
            take = min(free, rem // p)
            ans += 2 * take
            rem -= take * p

        ans += rem // min_price
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[1, 6], [2, 4], [3, 5]], 19, 5),
        ([[2, 8], [1, 10], [6, 6], [4, 12], [5, 20], [5, 17]], 35, 7),
    ]
    for idx, (items, budget, expected) in enumerate(test_cases):
        result = sol.maximumSaleItems(items, budget)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
