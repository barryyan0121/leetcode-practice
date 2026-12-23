"""2336. 无限集中的最小数字"""

import heapq


class SmallestInfiniteSet:
    def __init__(self):
        self.cur = 1
        self.added_heap: list[int] = []
        self.added_set: set[int] = set()

    def popSmallest(self) -> int:
        if self.added_heap:
            val = heapq.heappop(self.added_heap)
            self.added_set.remove(val)
            return val
        val = self.cur
        self.cur += 1
        return val

    def addBack(self, num: int) -> None:
        if num < self.cur and num not in self.added_set:
            self.added_set.add(num)
            heapq.heappush(self.added_heap, num)


if __name__ == "__main__":
    test_cases = [
        [
            ("addBack", [2], None),
            ("popSmallest", [], 1),
            ("popSmallest", [], 2),
            ("popSmallest", [], 3),
            ("addBack", [1], None),
            ("popSmallest", [], 1),
            ("popSmallest", [], 4),
            ("popSmallest", [], 5),
        ]
    ]
    for i, ops in enumerate(test_cases):
        obj = SmallestInfiniteSet()
        for op, args, expected in ops:
            result = getattr(obj, op)(*args)
            assert (
                result == expected
            ), f"Test case {i} op {op} failed: expected {expected}, got {result}"
    print("All test cases passed!")
