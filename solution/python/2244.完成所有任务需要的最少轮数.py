"""2244. 完成所有任务需要的最少轮数"""

from collections import Counter


class Solution:
    def minimumRounds(self, tasks: list[int]) -> int:
        cnt = Counter(tasks)
        ans = 0
        for c in cnt.values():
            if c == 1:
                return -1
            ans += (c + 2) // 3
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([2, 2, 3, 3, 2, 4, 4, 4, 4, 4], 4),
        ([2, 3, 3], -1),
    ]
    for i, (tasks, expected) in enumerate(test_cases):
        result = sol.minimumRounds(tasks)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
