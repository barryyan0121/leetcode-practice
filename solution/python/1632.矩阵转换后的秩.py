"""1632. 矩阵转换后的秩"""

from collections import defaultdict


class Solution:
    def matrixRankTransform(self, matrix: list[list[int]]) -> list[list[int]]:
        rows, cols = len(matrix), len(matrix[0])
        value_cells: dict[int, list[tuple[int, int]]] = defaultdict(list)
        for r in range(rows):
            for c in range(cols):
                value_cells[matrix[r][c]].append((r, c))

        row_max = [0] * rows
        col_max = [0] * cols
        ans = [[0] * cols for _ in range(rows)]

        for val in sorted(value_cells):
            parent: dict[int, int] = {}

            def find(x: int) -> int:
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                return x

            for r, c in value_cells[val]:
                rc = r
                cc = c + rows
                if rc not in parent:
                    parent[rc] = rc
                if cc not in parent:
                    parent[cc] = cc
                parent[find(rc)] = find(cc)

            group_rank: dict[int, int] = defaultdict(int)
            for r, c in value_cells[val]:
                root = find(r)
                group_rank[root] = max(
                    group_rank[root], row_max[r] + 1, col_max[c] + 1
                )

            for r, c in value_cells[val]:
                rk = group_rank[find(r)]
                ans[r][c] = rk
                row_max[r] = rk
                col_max[c] = rk

        return ans


if __name__ == "__main__":
    test_cases = [
        ([[1, 2], [3, 4]], [[1, 2], [2, 3]]),
        ([[7, 7], [7, 7]], [[1, 1], [1, 1]]),
        (
            [[20, -21, 14], [-19, 4, 19], [22, -47, 24], [-19, 4, 19]],
            [[4, 2, 3], [1, 3, 4], [5, 1, 6], [1, 3, 4]],
        ),
    ]
    for _, (matrix, expected) in enumerate(test_cases):
        assert Solution().matrixRankTransform(matrix) == expected
