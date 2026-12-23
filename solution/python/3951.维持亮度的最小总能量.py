"""3951. 维持亮度的最小总能量"""


class Solution:
    def minEnergy(
        self, n: int, brightness: int, intervals: list[list[int]]
    ) -> int:
        bulbs = (brightness + 2) // 3
        intervals.sort()
        total_time = 0
        cur_s, cur_e = intervals[0]
        for s, e in intervals[1:]:
            if s <= cur_e + 1:
                if e > cur_e:
                    cur_e = e
            else:
                total_time += cur_e - cur_s + 1
                cur_s, cur_e = s, e
        total_time += cur_e - cur_s + 1
        return bulbs * total_time


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (5, 5, [[6, 12]], 14),
        (2, 1, [[0, 0], [2, 2]], 2),
        (4, 2, [[1, 3], [2, 4]], 4),
    ]
    for idx, (n, brightness, intervals, expected) in enumerate(test_cases):
        result = sol.minEnergy(n, brightness, [iv[:] for iv in intervals])
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
