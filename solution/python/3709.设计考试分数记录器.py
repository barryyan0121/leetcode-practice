"""3709. 设计考试分数记录器"""

from bisect import bisect_left, bisect_right


class ExamTracker:
    def __init__(self) -> None:
        self.times: list[int] = []
        self.prefix: list[int] = [0]

    def record(self, time: int, score: int) -> None:
        self.times.append(time)
        self.prefix.append(self.prefix[-1] + score)

    def totalScore(self, startTime: int, endTime: int) -> int:
        l = bisect_left(self.times, startTime)
        r = bisect_right(self.times, endTime)
        return self.prefix[r] - self.prefix[l]


if __name__ == "__main__":
    test_cases = [
        (
            [
                ("record", 1, 98),
                ("totalScore", 1, 1),
                ("record", 5, 99),
                ("totalScore", 1, 3),
                ("totalScore", 1, 5),
                ("totalScore", 3, 4),
                ("totalScore", 2, 5),
            ],
            [None, 98, None, 98, 197, 0, 99],
        ),
    ]
    for i, (ops, expected) in enumerate(test_cases):
        tracker = ExamTracker()
        actual = []
        for op, a, b in ops:
            if op == "record":
                actual.append(tracker.record(a, b))
            else:
                actual.append(tracker.totalScore(a, b))
        assert actual == expected, f"Case {i} failed: expected {expected}, got {actual}"
    print(f"All {len(test_cases)} test cases passed!")
