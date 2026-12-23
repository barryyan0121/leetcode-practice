"""2037. 使每位学生都有座位的最少移动次数"""


class Solution:
    def minMovesToSeat(self, seats: list[int], students: list[int]) -> int:
        seats.sort()
        students.sort()
        return sum(abs(a - b) for a, b in zip(seats, students))


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([3, 1, 5], [2, 7, 4], 4),
        ([4, 1, 5, 9], [1, 3, 2, 6], 7),
        ([2, 2, 6, 6], [1, 3, 2, 6], 4),
    ]
    for i, (seats, students, expected) in enumerate(test_cases):
        result = sol.minMovesToSeat(seats[:], students[:])
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
