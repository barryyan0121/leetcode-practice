"""3923. 得到目标点的最少代数"""

from typing import List


class Solution:
    def minGenerations(self, points: List[List[int]], target: List[int]) -> int:
        target_t = (target[0], target[1], target[2])
        seen = {(p[0], p[1], p[2]) for p in points}
        if target_t in seen:
            return 0

        all_pts = list(seen)
        frontier = list(seen)
        gen = 0
        while frontier:
            gen += 1
            new_pts: set[tuple[int, int, int]] = set()
            for x1, y1, z1 in frontier:
                for x2, y2, z2 in all_pts:
                    if x1 == x2 and y1 == y2 and z1 == z2:
                        continue
                    mid = ((x1 + x2) // 2, (y1 + y2) // 2, (z1 + z2) // 2)
                    if mid not in seen:
                        new_pts.add(mid)
            if not new_pts:
                return -1
            if target_t in new_pts:
                return gen
            seen.update(new_pts)
            all_pts.extend(new_pts)
            frontier = list(new_pts)
        return -1


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[0, 0, 0], [6, 6, 6]], [3, 3, 3], 1),
        ([[0, 0, 0], [5, 5, 5]], [1, 1, 1], 2),
        ([[0, 0, 0], [2, 2, 2], [3, 3, 3]], [2, 2, 2], 0),
        ([[1, 2, 3]], [5, 5, 5], -1),
    ]
    for idx, (points, target, expected) in enumerate(test_cases):
        result = sol.minGenerations(points, target)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
