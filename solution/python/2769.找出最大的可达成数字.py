"""2769. 找出最大的可达成数字"""


class Solution:
    def theMaximumAchievableX(self, num: int, t: int) -> int:
        return num + 2 * t


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (4, 1, 6),
        (3, 2, 7),
    ]
    for idx, (num, t, expected) in enumerate(test_cases):
        result = solution.theMaximumAchievableX(num, t)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
