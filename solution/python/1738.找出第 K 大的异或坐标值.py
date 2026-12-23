"""1738. 找出第 K 大的异或坐标值"""


class Solution:
    def kthLargestValue(self, matrix: list[list[int]], k: int) -> int:
        m, n = len(matrix), len(matrix[0])
        pre = [[0] * (n + 1) for _ in range(m + 1)]
        vals: list[int] = []
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                val = (
                    pre[i - 1][j]
                    ^ pre[i][j - 1]
                    ^ pre[i - 1][j - 1]
                    ^ matrix[i - 1][j - 1]
                )
                pre[i][j] = val
                vals.append(val)
        vals.sort(reverse=True)
        return vals[k - 1]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[5, 2], [1, 6]], 1, 7),
        ([[5, 2], [1, 6]], 2, 5),
        ([[5, 2], [1, 6]], 3, 4),
    ]
    for i, (matrix, k, expected) in enumerate(test_cases):
        result = sol.kthLargestValue(matrix, k)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
