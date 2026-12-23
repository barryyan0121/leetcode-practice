"""2589. 完成所有任务的最少时间"""


class Solution:
    def findMinimumTime(self, tasks: list[list[int]]) -> int:
        tasks.sort(key=lambda t: t[1])
        run = [False] * 2001
        for start, end, duration in tasks:
            duration -= sum(run[start : end + 1])
            t = end
            while duration > 0:
                if not run[t]:
                    run[t] = True
                    duration -= 1
                t -= 1
        return sum(run)


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([[2, 3, 1], [4, 5, 1], [1, 5, 2]], 2),
        ([[1, 3, 2], [2, 5, 3], [5, 6, 2]], 4),
    ]
    for idx, (tasks, expected) in enumerate(test_cases):
        result = solution.findMinimumTime([t[:] for t in tasks])
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
