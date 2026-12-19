"""1172. 餐盘栈"""

import heapq


class DinnerPlates:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.stacks: list[list[int]] = []
        self.not_full: list[int] = []

    def push(self, val: int) -> None:
        while self.not_full and (
            self.not_full[0] >= len(self.stacks)
            or len(self.stacks[self.not_full[0]]) == self.capacity
        ):
            heapq.heappop(self.not_full)

        if not self.not_full:
            self.stacks.append([val])
            if self.capacity > 1:
                heapq.heappush(self.not_full, len(self.stacks) - 1)
        else:
            idx = self.not_full[0]
            self.stacks[idx].append(val)
            if len(self.stacks[idx]) == self.capacity:
                heapq.heappop(self.not_full)

    def pop(self) -> int:
        while self.stacks and not self.stacks[-1]:
            self.stacks.pop()
        if not self.stacks:
            return -1
        return self.popAtStack(len(self.stacks) - 1)

    def popAtStack(self, index: int) -> int:
        if index < 0 or index >= len(self.stacks) or not self.stacks[index]:
            return -1
        if len(self.stacks[index]) == self.capacity:
            heapq.heappush(self.not_full, index)
        return self.stacks[index].pop()


if __name__ == "__main__":
    dp = DinnerPlates(2)
    for v in (1, 2, 3, 4, 5):
        dp.push(v)
    test_cases = [
        (lambda: dp.popAtStack(0), 2),
        (lambda: (dp.push(20), dp.push(21), dp.popAtStack(0))[2], 20),
        (lambda: dp.popAtStack(2), 21),
        (lambda: dp.pop(), 5),
        (lambda: dp.pop(), 4),
        (lambda: dp.pop(), 3),
        (lambda: dp.pop(), 1),
        (lambda: dp.pop(), -1),
    ]
    for _, (op, expected) in enumerate(test_cases):
        assert op() == expected
