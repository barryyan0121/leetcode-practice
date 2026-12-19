"""1670. 设计前中后队列"""

from collections import deque


class FrontMiddleBackQueue:
    def __init__(self):
        self.left: deque[int] = deque()
        self.right: deque[int] = deque()

    def _rebalance(self) -> None:
        if len(self.left) > len(self.right):
            self.right.appendleft(self.left.pop())
        elif len(self.right) > len(self.left) + 1:
            self.left.append(self.right.popleft())

    def pushFront(self, val: int) -> None:
        self.left.appendleft(val)
        self._rebalance()

    def pushMiddle(self, val: int) -> None:
        self.left.append(val)
        self._rebalance()

    def pushBack(self, val: int) -> None:
        self.right.append(val)
        self._rebalance()

    def popFront(self) -> int:
        if not self.right:
            return -1
        val = self.left.popleft() if self.left else self.right.popleft()
        self._rebalance()
        return val

    def popMiddle(self) -> int:
        if not self.right:
            return -1
        if len(self.left) == len(self.right):
            val = self.left.pop()
        else:
            val = self.right.popleft()
        self._rebalance()
        return val

    def popBack(self) -> int:
        if not self.right:
            return -1
        val = self.right.pop()
        self._rebalance()
        return val


if __name__ == "__main__":
    q = FrontMiddleBackQueue()
    q.pushFront(1)
    q.pushBack(2)
    q.pushMiddle(3)
    q.pushMiddle(4)
    test_cases = [
        (q.popFront, 1),
        (q.popMiddle, 3),
        (q.popMiddle, 4),
        (q.popBack, 2),
        (q.popFront, -1),
    ]
    for _, (fn, expected) in enumerate(test_cases):
        assert fn() == expected
