"""1483. 树节点的第 K 个祖先"""


class TreeAncestor:
    def __init__(self, n: int, parent: list[int]):
        self.log = 16
        self.up = [[-1] * n for _ in range(self.log)]
        self.up[0] = list(parent)
        for j in range(1, self.log):
            for i in range(n):
                prev = self.up[j - 1][i]
                if prev != -1:
                    self.up[j][i] = self.up[j - 1][prev]

    def getKthAncestor(self, node: int, k: int) -> int:
        for j in range(self.log):
            if (k >> j) & 1:
                node = self.up[j][node]
                if node == -1:
                    return -1
        return node


if __name__ == "__main__":
    ta = TreeAncestor(7, [-1, 0, 0, 1, 1, 2, 2])
    test_cases = [
        ((3, 1), 1),
        ((5, 2), 0),
        ((6, 3), -1),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert ta.getKthAncestor(*args) == expected
