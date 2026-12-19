"""1640. 能否连接形成数组"""


class Solution:
    def canFormArray(self, arr: list[int], pieces: list[list[int]]) -> bool:
        mapping = {p[0]: p for p in pieces}
        i, n = 0, len(arr)
        while i < n:
            if arr[i] not in mapping:
                return False
            piece = mapping[arr[i]]
            if arr[i : i + len(piece)] != piece:
                return False
            i += len(piece)
        return True


if __name__ == "__main__":
    test_cases = [
        (([15, 88], [[88], [15]]), True),
        (([49, 18, 16], [[16, 18, 49]]), False),
        (([91, 4, 64, 78], [[78], [4, 64], [91]]), True),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().canFormArray(*args) == expected
