"""1700. 无法吃午餐的学生数量"""


class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        cnt = [students.count(0), students.count(1)]
        for s in sandwiches:
            if cnt[s] == 0:
                break
            cnt[s] -= 1
        return cnt[0] + cnt[1]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 1, 0, 0], [0, 1, 0, 1], 0),
        ([1, 1, 1, 0, 0, 1], [1, 0, 0, 0, 1, 1], 3),
    ]
    for i, (students, sandwiches, expected) in enumerate(test_cases):
        result = sol.countStudents(students, sandwiches)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
