"""1817. 查找用户活跃分钟数"""

from collections import defaultdict


class Solution:
    def findingUsersActiveMinutes(self, logs: list[list[int]], k: int) -> list[int]:
        user_mins: dict[int, set[int]] = defaultdict(set)
        for uid, t in logs:
            user_mins[uid].add(t)
        ans = [0] * k
        for mins in user_mins.values():
            if len(mins) <= k:
                ans[len(mins) - 1] += 1
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[0, 5], [1, 2], [0, 2], [0, 5], [1, 3]], 5, [0, 2, 0, 0, 0]),
        ([[1, 1], [2, 2], [2, 3]], 4, [1, 1, 0, 0]),
    ]
    for i, (logs, k, expected) in enumerate(test_cases):
        result = sol.findingUsersActiveMinutes(logs, k)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
