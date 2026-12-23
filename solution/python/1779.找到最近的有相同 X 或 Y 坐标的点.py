"""1779. 找到最近的有相同 X 或 Y 坐标的点"""


class Solution:
    def nearestValidPoint(self, x: int, y: int, points: list[list[int]]) -> int:
        best_dist = float("inf")
        best_idx = -1
        for i, (px, py) in enumerate(points):
            if px == x or py == y:
                dist = abs(px - x) + abs(py - y)
                if dist < best_dist:
                    best_dist = dist
                    best_idx = i
        return best_idx


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (3, 4, [[1, 2], [3, 1], [2, 4], [2, 3], [4, 4]], 2),
        (3, 4, [[3, 4]], 0),
        (3, 4, [[2, 3]], -1),
    ]
    for i, (x, y, points, expected) in enumerate(test_cases):
        result = sol.nearestValidPoint(x, y, points)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
