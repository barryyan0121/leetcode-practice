"""2276. 统计区间中的整数数目"""

from bisect import bisect_left


class CountIntervals:
    def __init__(self):
        self.intervals: list[tuple[int, int]] = []
        self.total = 0

    def add(self, left: int, right: int) -> None:
        idx = bisect_left(self.intervals, (left, right))
        if idx > 0 and self.intervals[idx - 1][1] >= left - 1:
            idx -= 1
        end = idx
        new_l, new_r = left, right
        while end < len(self.intervals) and self.intervals[end][0] <= new_r + 1:
            il, ir = self.intervals[end]
            if il < new_l:
                new_l = il
            if ir > new_r:
                new_r = ir
            self.total -= ir - il + 1
            end += 1
        self.intervals[idx:end] = [(new_l, new_r)]
        self.total += new_r - new_l + 1

    def count(self) -> int:
        return self.total


if __name__ == "__main__":
    test_cases = [
        [
            ("add", [2, 3], None),
            ("add", [7, 10], None),
            ("count", [], 6),
            ("add", [5, 8], None),
            ("count", [], 8),
        ]
    ]
    for i, ops in enumerate(test_cases):
        ci = CountIntervals()
        for op, args, expected in ops:
            result = getattr(ci, op)(*args)
            assert (
                result == expected
            ), f"Test case {i} op {op} failed: expected {expected}, got {result}"
    print("All test cases passed!")
