"""1828. 统计一个圆中点的数目"""


class Solution:
    def countPoints(
        self, points: list[list[int]], queries: list[list[int]]
    ) -> list[int]:
        ans: list[int] = []
        for cx, cy, r in queries:
            r2 = r * r
            ans.append(sum(1 for x, y in points if (x - cx) ** 2 + (y - cy) ** 2 <= r2))
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (
            [[1, 3], [3, 3], [5, 3], [2, 2]],
            [[2, 3, 1], [4, 3, 1], [1, 1, 2]],
            [3, 2, 2],
        ),
        (
            [[1, 1], [2, 2], [3, 3], [4, 4], [5, 5]],
            [[1, 2, 2], [2, 2, 2], [4, 3, 2], [4, 3, 3]],
            [2, 3, 2, 4],
        ),
    ]
    for i, (points, queries, expected) in enumerate(test_cases):
        result = sol.countPoints(points, queries)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
