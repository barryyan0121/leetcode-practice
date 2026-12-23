"""2661. 找出叠涂元素"""


class Solution:
    def firstCompleteIndex(self, arr: list[int], mat: list[list[int]]) -> int:
        m, n = len(mat), len(mat[0])
        pos: dict[int, tuple[int, int]] = {}
        for i in range(m):
            for j in range(n):
                pos[mat[i][j]] = (i, j)
        row_cnt = [0] * m
        col_cnt = [0] * n
        for idx, val in enumerate(arr):
            r, c = pos[val]
            row_cnt[r] += 1
            col_cnt[c] += 1
            if row_cnt[r] == n or col_cnt[c] == m:
                return idx
        return -1


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([1, 3, 4, 2], [[1, 4], [2, 3]], 2),
        ([2, 8, 7, 4, 1, 3, 5, 6, 9], [[3, 2, 5], [1, 4, 6], [8, 7, 9]], 3),
    ]
    for idx, (arr, mat, expected) in enumerate(test_cases):
        result = solution.firstCompleteIndex(arr, mat)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
