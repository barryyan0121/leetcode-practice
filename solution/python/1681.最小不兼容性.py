"""1681. 最小不兼容性"""

from itertools import combinations


class Solution:
    def minimumIncompatibility(self, nums: list[int], k: int) -> int:
        n = len(nums)
        group_size = n // k
        if group_size == 1:
            return 0

        valid: dict[int, int] = {}
        for comb in combinations(range(n), group_size):
            vals = [nums[i] for i in comb]
            if len(set(vals)) == group_size:
                mask = 0
                for i in comb:
                    mask |= 1 << i
                valid[mask] = max(vals) - min(vals)

        inf = 10**9
        full = (1 << n) - 1
        dp = [inf] * (1 << n)
        dp[0] = 0

        for mask in range(1 << n):
            if dp[mask] == inf:
                continue
            rem = full ^ mask
            if rem == 0:
                continue
            # Pick subsets containing the lowest unset bit to avoid duplicate permutations
            first_bit = rem & -rem
            for sub, cost in valid.items():
                if (sub & first_bit) and (sub & mask) == 0:
                    nxt = mask | sub
                    if dp[mask] + cost < dp[nxt]:
                        dp[nxt] = dp[mask] + cost

        return dp[full] if dp[full] < inf else -1


if __name__ == "__main__":
    test_cases = [
        (([1, 2, 1, 4], 2), 4),
        (([6, 3, 8, 1, 3, 1, 2, 2], 4), 6),
        (([5, 3, 3, 6, 3, 3], 3), -1),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().minimumIncompatibility(*args) == expected
