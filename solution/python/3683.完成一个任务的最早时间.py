"""3683. 完成一个任务的最早时间"""


class Solution:
    def earliestTime(self, tasks: list[list[int]]) -> int:
        return min(s + t for s, t in tasks)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[1, 6], [2, 3]], 5),
        ([[100, 100], [100, 100], [100, 100]], 200),
    ]
    for i, (tasks, expected) in enumerate(test_cases):
        result = sol.earliestTime(tasks)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
