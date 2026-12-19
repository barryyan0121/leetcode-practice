"""1439. 有序矩阵中的第 k 个最小数组和"""

import heapq


class Solution:
    def kthSmallest(self, mat: list[list[int]], k: int) -> int:
        def merge_two(a: list[int], b: list[int]) -> list[int]:
            heap = [(a[0] + b[0], 0, 0)]
            visited = {(0, 0)}
            res: list[int] = []
            while heap and len(res) < k:
                s, i, j = heapq.heappop(heap)
                res.append(s)
                if i + 1 < len(a) and (i + 1, j) not in visited:
                    visited.add((i + 1, j))
                    heapq.heappush(heap, (a[i + 1] + b[j], i + 1, j))
                if j + 1 < len(b) and (i, j + 1) not in visited:
                    visited.add((i, j + 1))
                    heapq.heappush(heap, (a[i] + b[j + 1], i, j + 1))
            return res

        prev = mat[0][:k]
        for row in mat[1:]:
            prev = merge_two(prev, row)
        return prev[k - 1]


if __name__ == "__main__":
    test_cases = [
        (([[1, 3, 11], [2, 4, 6]], 5), 7),
        (([[1, 3, 11], [2, 4, 6]], 9), 17),
        (([[1, 10, 10], [1, 4, 5], [2, 3, 6]], 7), 9),
        (([[1, 1, 10], [2, 2, 9]], 7), 12),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().kthSmallest(*args) == expected
