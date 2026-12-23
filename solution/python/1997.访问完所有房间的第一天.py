"""1997. 访问完所有房间的第一天"""


class Solution:
    def firstDayBeenInAllRooms(self, nextVisit: list[int]) -> int:
        mod = 10**9 + 7
        n = len(nextVisit)
        dp = [0] * n
        for i in range(1, n):
            dp[i] = (2 * dp[i - 1] - dp[nextVisit[i - 1]] + 2) % mod
        return dp[-1]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([0, 0], 2),
        ([0, 0, 2], 6),
        ([0, 1, 2, 0], 6),
    ]
    for i, (next_visit, expected) in enumerate(test_cases):
        result = sol.firstDayBeenInAllRooms(next_visit)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
