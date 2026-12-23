"""2924. 找到冠军 II"""


class Solution:
    def findChampion(self, n: int, edges: list[list[int]]) -> int:
        indeg = [0] * n
        for _, v in edges:
            indeg[v] += 1
        champs = [i for i, d in enumerate(indeg) if d == 0]
        return champs[0] if len(champs) == 1 else -1


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (3, [[0, 1], [1, 2]], 0),
        (4, [[0, 2], [1, 3], [1, 2]], -1),
    ]
    for idx, (n, edges, expected) in enumerate(test_cases):
        result = solution.findChampion(n, edges)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
