"""2651. 计算列车到站时间"""


class Solution:
    def findDelayedArrivalTime(self, arrivalTime: int, delayedTime: int) -> int:
        return (arrivalTime + delayedTime) % 24


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (15, 5, 20),
        (13, 11, 0),
    ]
    for idx, (arrivalTime, delayedTime, expected) in enumerate(test_cases):
        result = solution.findDelayedArrivalTime(arrivalTime, delayedTime)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
