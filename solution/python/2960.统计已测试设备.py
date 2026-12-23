"""2960. 统计已测试设备"""


class Solution:
    def countTestedDevices(self, batteryPercentages: list[int]) -> int:
        tested = 0
        for b in batteryPercentages:
            if b > tested:
                tested += 1
        return tested


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([1, 1, 2, 1, 3], 3),
        ([0, 1, 2], 2),
    ]
    for idx, (batteryPercentages, expected) in enumerate(test_cases):
        result = solution.countTestedDevices(batteryPercentages)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
