"""1620. 网络信号最好的坐标"""

import math


class Solution:
    def bestCoordinate(self, towers: list[list[int]], radius: int) -> list[int]:
        max_x = max(t[0] for t in towers)
        max_y = max(t[1] for t in towers)
        best_q = -1
        best_coord = [0, 0]

        for x in range(max_x + 1):
            for y in range(max_y + 1):
                quality = 0
                for tx, ty, q in towers:
                    d2 = (x - tx) ** 2 + (y - ty) ** 2
                    if d2 <= radius * radius:
                        quality += int(q / (1 + math.sqrt(d2)))
                if quality > best_q:
                    best_q = quality
                    best_coord = [x, y]

        return best_coord


if __name__ == "__main__":
    test_cases = [
        (([[1, 2, 5], [2, 1, 7], [3, 1, 9]], 2), [2, 1]),
        (([[23, 11, 21]], 9), [23, 11]),
        (([[1, 2, 13], [2, 1, 7], [0, 1, 9]], 2), [1, 2]),
        (([[42, 0, 0]], 7), [0, 0]),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().bestCoordinate(*args) == expected
