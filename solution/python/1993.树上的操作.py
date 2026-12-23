"""1993. 树上的操作"""


class LockingTree:
    def __init__(self, parent: list[int]):
        self.parent = parent
        n = len(parent)
        self.children: list[list[int]] = [[] for _ in range(n)]
        for i in range(1, n):
            self.children[parent[i]].append(i)
        self.locked = [-1] * n

    def lock(self, num: int, user: int) -> bool:
        if self.locked[num] != -1:
            return False
        self.locked[num] = user
        return True

    def unlock(self, num: int, user: int) -> bool:
        if self.locked[num] != user:
            return False
        self.locked[num] = -1
        return True

    def upgrade(self, num: int, user: int) -> bool:
        # Check node and all ancestors are unlocked
        cur = num
        while cur != -1:
            if self.locked[cur] != -1:
                return False
            cur = self.parent[cur]

        # Check at least one locked descendant and unlock all descendants
        found = False
        stack = list(self.children[num])
        while stack:
            node = stack.pop()
            if self.locked[node] != -1:
                found = True
                self.locked[node] = -1
            stack.extend(self.children[node])

        if not found:
            return False
        self.locked[num] = user
        return True


if __name__ == "__main__":
    test_cases = [
        (
            [-1, 0, 0, 1, 1, 2, 2],
            [
                ("lock", [2, 2], True),
                ("unlock", [2, 3], False),
                ("unlock", [2, 2], True),
                ("lock", [4, 5], True),
                ("upgrade", [0, 1], True),
                ("lock", [0, 1], False),
            ],
        )
    ]
    for i, (parent, ops) in enumerate(test_cases):
        tree = LockingTree(parent)
        for op, args, expected in ops:
            result = getattr(tree, op)(*args)
            assert (
                result == expected
            ), f"Test case {i} op {op} failed: expected {expected}, got {result}"
    print("All test cases passed!")
