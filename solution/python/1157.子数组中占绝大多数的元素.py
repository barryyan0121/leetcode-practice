"""1157. 子数组中占绝大多数的元素"""

from bisect import bisect_left, bisect_right
from collections import defaultdict


class MajorityChecker:
    def __init__(self, arr: list[int]):
        self.n = len(arr)
        self.arr = arr
        self.pos: dict[int, list[int]] = defaultdict(list)
        for i, val in enumerate(arr):
            self.pos[val].append(i)
        self.tree: list[tuple[int, int]] = [(0, 0)] * (4 * self.n)
        if self.n > 0:
            self._build(1, 0, self.n - 1)

    @staticmethod
    def _merge(
        left_node: tuple[int, int], right_node: tuple[int, int]
    ) -> tuple[int, int]:
        v1, c1 = left_node
        v2, c2 = right_node
        if v1 == v2:
            return (v1, c1 + c2)
        if c1 >= c2:
            return (v1, c1 - c2)
        return (v2, c2 - c1)

    def _build(self, node: int, l: int, r: int) -> None:
        if l == r:
            self.tree[node] = (self.arr[l], 1)
            return
        mid = (l + r) // 2
        self._build(node * 2, l, mid)
        self._build(node * 2 + 1, mid + 1, r)
        self.tree[node] = self._merge(self.tree[node * 2], self.tree[node * 2 + 1])

    def _query_tree(
        self, node: int, l: int, r: int, ql: int, qr: int
    ) -> tuple[int, int]:
        if ql <= l and r <= qr:
            return self.tree[node]
        mid = (l + r) // 2
        if qr <= mid:
            return self._query_tree(node * 2, l, mid, ql, qr)
        if ql > mid:
            return self._query_tree(node * 2 + 1, mid + 1, r, ql, qr)
        left_res = self._query_tree(node * 2, l, mid, ql, qr)
        right_res = self._query_tree(node * 2 + 1, mid + 1, r, ql, qr)
        return self._merge(left_res, right_res)

    def query(self, left: int, right: int, threshold: int) -> int:
        cand, _ = self._query_tree(1, 0, self.n - 1, left, right)
        indices = self.pos[cand]
        count = bisect_right(indices, right) - bisect_left(indices, left)
        return cand if count >= threshold else -1


if __name__ == "__main__":
    checker = MajorityChecker([1, 1, 2, 2, 1, 1])
    test_cases = [
        ((0, 5, 4), 1),
        ((0, 3, 3), -1),
        ((2, 3, 2), 2),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert checker.query(*args) == expected
