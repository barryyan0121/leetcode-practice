"""1825. 求出 MK 平均值"""

from collections import deque


class MKAverage:
    def __init__(self, m: int, k: int):
        self.m = m
        self.k = k
        self.max_val = 100000
        self.q: deque[int] = deque()
        self.cnt_bit = [0] * (self.max_val + 1)
        self.sum_bit = [0] * (self.max_val + 1)

    def _add(self, bit: list[int], idx: int, delta: int) -> None:
        n = self.max_val
        while idx <= n:
            bit[idx] += delta
            idx += idx & -idx

    def _query(self, bit: list[int], idx: int) -> int:
        s = 0
        while idx > 0:
            s += bit[idx]
            idx -= idx & -idx
        return s

    def _sum_smallest(self, count: int) -> int:
        if count <= 0:
            return 0
        pos = 0
        acc = 0
        bit_mask = 1 << 16  # 65536 <= 100000 < 131072
        while bit_mask:
            nxt = pos + bit_mask
            if nxt <= self.max_val and acc + self.cnt_bit[nxt] < count:
                pos = nxt
                acc += self.cnt_bit[nxt]
            bit_mask >>= 1
        val = pos + 1
        sum_before = self._query(self.sum_bit, pos)
        return sum_before + (count - acc) * val

    def addElement(self, num: int) -> None:
        self.q.append(num)
        self._add(self.cnt_bit, num, 1)
        self._add(self.sum_bit, num, num)
        if len(self.q) > self.m:
            old = self.q.popleft()
            self._add(self.cnt_bit, old, -1)
            self._add(self.sum_bit, old, -old)

    def calculateMKAverage(self) -> int:
        if len(self.q) < self.m:
            return -1
        low = self._sum_smallest(self.k)
        high = self._sum_smallest(self.m - self.k)
        return (high - low) // (self.m - 2 * self.k)


if __name__ == "__main__":
    test_cases = [
        (
            3,
            1,
            [
                ("addElement", [3], None),
                ("addElement", [1], None),
                ("calculateMKAverage", [], -1),
                ("addElement", [10], None),
                ("calculateMKAverage", [], 3),
                ("addElement", [5], None),
                ("addElement", [5], None),
                ("addElement", [5], None),
                ("calculateMKAverage", [], 5),
            ],
        )
    ]
    for i, (m, k, ops) in enumerate(test_cases):
        obj = MKAverage(m, k)
        for op, args, expected in ops:
            result = getattr(obj, op)(*args)
            assert (
                result == expected
            ), f"Test case {i} op {op} failed: expected {expected}, got {result}"
    print("All test cases passed!")
