"""2798. 满足目标工作时长的员工数目"""


class Solution:
    def numberOfEmployeesWhoMetTarget(self, hours: list[int], target: int) -> int:
        return sum(1 for h in hours if h >= target)


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([0, 1, 2, 3, 4], 2, 3),
        ([5, 1, 4, 2, 2], 6, 0),
    ]
    for idx, (hours, target, expected) in enumerate(test_cases):
        result = solution.numberOfEmployeesWhoMetTarget(hours, target)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
