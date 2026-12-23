"""1883. 准时抵达会议现场的最小跳过休息次数"""


class Solution:
    def minSkips(self, dist: list[int], speed: int, hoursBefore: int) -> int:
        n = len(dist)
        inf = 10**18
        dp = [inf] * (n + 1)
        dp[0] = 0
        for i, d in enumerate(dist):
            ndp = [inf] * (n + 1)
            for j in range(i + 1):
                if dp[j] == inf:
                    continue
                # Do not skip rest after road i (no rest needed after last road)
                t_no_skip = dp[j] + d
                if i < n - 1:
                    t_no_skip = ((t_no_skip + speed - 1) // speed) * speed
                if t_no_skip < ndp[j]:
                    ndp[j] = t_no_skip
                # Skip rest after road i
                if j + 1 <= n and dp[j] + d < ndp[j + 1]:
                    ndp[j + 1] = dp[j] + d
            dp = ndp

        limit = hoursBefore * speed
        for j in range(n + 1):
            if dp[j] <= limit:
                return j
        return -1


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 3, 2], 4, 2, 1),
        ([7, 3, 5, 5], 2, 10, 2),
        ([7, 3, 5, 5], 1, 10, -1),
    ]
    for i, (dist, speed, hours_before, expected) in enumerate(test_cases):
        result = sol.minSkips(dist, speed, hours_before)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
