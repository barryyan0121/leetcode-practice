"""1654. 到家的最少跳跃次数"""

from collections import deque


class Solution:
    def minimumJumps(self, forbidden: list[int], a: int, b: int, x: int) -> int:
        forb = set(forbidden)
        upper = max(max(forbidden, default=0) + a + b, x + b)
        visited = {(0, False)}
        dq = deque([(0, False, 0)])

        while dq:
            pos, back_used, steps = dq.popleft()
            if pos == x:
                return steps

            nxt = pos + a
            if nxt <= upper and nxt not in forb and (nxt, False) not in visited:
                visited.add((nxt, False))
                dq.append((nxt, False, steps + 1))

            if not back_used:
                prev = pos - b
                if prev >= 0 and prev not in forb and (prev, True) not in visited:
                    visited.add((prev, True))
                    dq.append((prev, True, steps + 1))

        return -1


if __name__ == "__main__":
    test_cases = [
        (([14, 4, 18, 1, 15], 3, 15, 9), 3),
        (([8, 3, 16, 6, 12, 20], 15, 13, 11), -1),
        (([1, 6, 2, 14, 5, 17, 4], 16, 9, 7), 2),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().minimumJumps(*args) == expected
