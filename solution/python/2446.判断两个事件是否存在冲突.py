"""2446. 判断两个事件是否存在冲突"""


class Solution:
    def haveConflict(self, event1: list[str], event2: list[str]) -> bool:
        return event1[0] <= event2[1] and event2[0] <= event1[1]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (["01:15", "02:00"], ["02:00", "03:00"], True),
        (["01:00", "02:00"], ["01:20", "03:00"], True),
        (["10:00", "11:00"], ["14:00", "15:00"], False),
    ]
    for i, (e1, e2, expected) in enumerate(test_cases):
        result = sol.haveConflict(e1, e2)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
