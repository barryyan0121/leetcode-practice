"""1494. 并行课程 II"""


class Solution:
    def minNumberOfSemesters(self, n: int, relations: list[list[int]], k: int) -> int:
        prereq = [0] * n
        for u, v in relations:
            prereq[v - 1] |= 1 << (u - 1)

        full = (1 << n) - 1
        dp = [n + 1] * (1 << n)
        dp[0] = 0

        for mask in range(1 << n):
            if dp[mask] == n + 1:
                continue
            avail = 0
            for i in range(n):
                if not (mask & (1 << i)) and (mask & prereq[i]) == prereq[i]:
                    avail |= 1 << i

            if avail.bit_count() <= k:
                nxt = mask | avail
                if dp[mask] + 1 < dp[nxt]:
                    dp[nxt] = dp[mask] + 1
            else:
                sub = avail
                while sub:
                    if sub.bit_count() == k:
                        nxt = mask | sub
                        if dp[mask] + 1 < dp[nxt]:
                            dp[nxt] = dp[mask] + 1
                    sub = (sub - 1) & avail

        return dp[full]


if __name__ == "__main__":
    test_cases = [
        ((4, [[2, 1], [3, 1], [1, 4]], 2), 3),
        ((5, [[2, 1], [3, 1], [4, 1], [1, 5]], 2), 4),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().minNumberOfSemesters(*args) == expected
