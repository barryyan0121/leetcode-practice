"""1625. 执行操作后字典序最小的字符串"""

from collections import deque


class Solution:
    def findLexSmallestString(self, s: str, a: int, b: int) -> str:
        n = len(s)
        visited = {s}
        dq = deque([s])
        best = s

        while dq:
            cur = dq.popleft()
            if cur < best:
                best = cur

            added = "".join(
                str((int(ch) + a) % 10) if i % 2 == 1 else ch
                for i, ch in enumerate(cur)
            )
            if added not in visited:
                visited.add(added)
                dq.append(added)

            rotated = cur[n - b :] + cur[: n - b]
            if rotated not in visited:
                visited.add(rotated)
                dq.append(rotated)

        return best


if __name__ == "__main__":
    test_cases = [
        (("5525", 9, 2), "2050"),
        (("74", 5, 1), "24"),
        (("0011", 4, 2), "0011"),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().findLexSmallestString(*args) == expected
