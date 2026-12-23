"""2034. 股票价格波动"""

import heapq


class StockPrice:
    def __init__(self):
        self.prices: dict[int, int] = {}
        self.latest_ts = 0
        self.max_heap: list[tuple[int, int]] = []
        self.min_heap: list[tuple[int, int]] = []

    def update(self, timestamp: int, price: int) -> None:
        self.prices[timestamp] = price
        if timestamp > self.latest_ts:
            self.latest_ts = timestamp
        heapq.heappush(self.max_heap, (-price, timestamp))
        heapq.heappush(self.min_heap, (price, timestamp))

    def current(self) -> int:
        return self.prices[self.latest_ts]

    def maximum(self) -> int:
        while -self.max_heap[0][0] != self.prices[self.max_heap[0][1]]:
            heapq.heappop(self.max_heap)
        return -self.max_heap[0][0]

    def minimum(self) -> int:
        while self.min_heap[0][0] != self.prices[self.min_heap[0][1]]:
            heapq.heappop(self.min_heap)
        return self.min_heap[0][0]


if __name__ == "__main__":
    test_cases = [
        [
            ("update", [1, 10], None),
            ("update", [2, 5], None),
            ("current", [], 5),
            ("maximum", [], 10),
            ("update", [1, 3], None),
            ("maximum", [], 5),
            ("update", [4, 2], None),
            ("minimum", [], 2),
        ]
    ]
    for i, ops in enumerate(test_cases):
        sp = StockPrice()
        for op, args, expected in ops:
            result = getattr(sp, op)(*args)
            assert (
                result == expected
            ), f"Test case {i} op {op} failed: expected {expected}, got {result}"
    print("All test cases passed!")
