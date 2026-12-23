"""2671. 频率跟踪器"""

from collections import defaultdict


class FrequencyTracker:
    def __init__(self) -> None:
        self.cnt: dict[int, int] = defaultdict(int)
        self.freq: dict[int, int] = defaultdict(int)

    def add(self, number: int) -> None:
        old = self.cnt[number]
        if old > 0:
            self.freq[old] -= 1
        self.cnt[number] = old + 1
        self.freq[old + 1] += 1

    def deleteOne(self, number: int) -> None:
        old = self.cnt[number]
        if old == 0:
            return
        self.freq[old] -= 1
        self.cnt[number] = old - 1
        if old - 1 > 0:
            self.freq[old - 1] += 1

    def hasFrequency(self, frequency: int) -> bool:
        return self.freq[frequency] > 0


if __name__ == "__main__":
    test_cases = [
        (
            [("add", 3), ("add", 3), ("hasFrequency", 2)],
            [None, None, True],
        ),
        (
            [("add", 1), ("deleteOne", 1), ("hasFrequency", 1)],
            [None, None, False],
        ),
        (
            [("hasFrequency", 2), ("add", 3), ("hasFrequency", 1)],
            [False, None, True],
        ),
    ]
    for idx, (ops, expected_list) in enumerate(test_cases):
        ft = FrequencyTracker()
        for (op, arg), expected in zip(ops, expected_list):
            if op == "add":
                ft.add(arg)
            elif op == "deleteOne":
                ft.deleteOne(arg)
            else:
                result = ft.hasFrequency(arg)
                assert (
                    result == expected
                ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
