"""2946. 循环移位后的矩阵相似检查"""


class Solution:
    def areSimilar(self, mat: list[list[int]], k: int) -> bool:
        n = len(mat[0])
        k %= n
        for row in mat:
            for j in range(n):
                if row[j] != row[(j + k) % n]:
                    return False
        return True


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([[1, 2, 1, 2], [5, 5, 5, 5], [6, 3, 6, 3]], 2, True),
        ([[2, 2], [2, 2]], 3, True),
        ([[1, 2]], 1, False),
    ]
    for idx, (mat, k, expected) in enumerate(test_cases):
        result = solution.areSimilar(mat, k)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
