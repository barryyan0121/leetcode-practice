"""2409. 统计共同度过的日子数"""


class Solution:
    def countDaysTogether(
        self, arriveAlice: str, leaveAlice: str, arriveBob: str, leaveBob: str
    ) -> int:
        days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

        def to_day(s: str) -> int:
            m, d = int(s[:2]), int(s[3:])
            return sum(days[: m - 1]) + d

        start = max(to_day(arriveAlice), to_day(arriveBob))
        end = min(to_day(leaveAlice), to_day(leaveBob))
        return max(0, end - start + 1)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("08-15", "08-18", "08-16", "08-19", 3),
        ("10-01", "10-31", "11-01", "12-31", 0),
    ]
    for i, (aa, la, ab, lb, expected) in enumerate(test_cases):
        result = sol.countDaysTogether(aa, la, ab, lb)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
