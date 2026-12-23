"""2363. 合并相似的物品"""

from collections import Counter


class Solution:
    def mergeSimilarItems(
        self, items1: list[list[int]], items2: list[list[int]]
    ) -> list[list[int]]:
        cnt: Counter[int] = Counter()
        for v, w in items1:
            cnt[v] += w
        for v, w in items2:
            cnt[v] += w
        return [[v, cnt[v]] for v in sorted(cnt)]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[1, 1], [4, 5], [3, 8]], [[3, 1], [1, 5]], [[1, 6], [3, 9], [4, 5]]),
        ([[1, 1], [3, 2], [2, 3]], [[2, 1], [3, 2], [1, 3]], [[1, 4], [2, 4], [3, 4]]),
    ]
    for i, (items1, items2, expected) in enumerate(test_cases):
        result = sol.mergeSimilarItems(items1, items2)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
