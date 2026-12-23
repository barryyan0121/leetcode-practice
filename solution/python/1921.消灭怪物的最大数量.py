"""1921. 消灭怪物的最大数量"""


class Solution:
    def eliminateMaximum(self, dist: list[int], speed: list[int]) -> int:
        arrival = sorted((d + s - 1) // s for d, s in zip(dist, speed))
        for i, t in enumerate(arrival):
            if t <= i:
                return i
        return len(arrival)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 3, 4], [1, 1, 1], 3),
        ([1, 1, 2, 3], [1, 1, 1, 1], 1),
        ([3, 2, 4], [5, 3, 2], 1),
    ]
    for i, (dist, speed, expected) in enumerate(test_cases):
        result = sol.eliminateMaximum(dist, speed)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
