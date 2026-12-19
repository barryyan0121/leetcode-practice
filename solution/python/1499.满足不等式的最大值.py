"""1499. 满足不等式的最大值"""

from collections import deque


class Solution:
    def findMaxValueOfEquation(self, points: list[list[int]], k: int) -> int:
        dq: deque[tuple[int, int]] = deque()
        best = -(10**18)

        for x, y in points:
            while dq and x - dq[0][1] > k:
                dq.popleft()
            if dq:
                val = dq[0][0] + x + y
                if val > best:
                    best = val
            diff = y - x
            while dq and dq[-1][0] <= diff:
                dq.pop()
            dq.append((diff, x))

        return best


if __name__ == "__main__":
    test_cases = [
        (([[1, 3], [2, 0], [5, 10], [6, -10]], 1), 4),
        (([[0, 0], [3, 0], [9, 2]], 3), 3),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().findMaxValueOfEquation(*args) == expected
