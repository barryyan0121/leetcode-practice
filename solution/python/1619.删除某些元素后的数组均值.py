"""1619. 删除某些元素后的数组均值"""


class Solution:
    def trimMean(self, arr: list[int]) -> float:
        arr.sort()
        n = len(arr)
        trim = n // 20
        trimmed = arr[trim : n - trim]
        return sum(trimmed) / len(trimmed)


if __name__ == "__main__":
    test_cases = [
        (
            [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3],
            2.0,
        ),
        (
            [6, 2, 7, 5, 1, 2, 0, 3, 10, 2, 5, 0, 5, 5, 0, 8, 7, 6, 8, 0],
            4.0,
        ),
    ]
    for _, (arr, expected) in enumerate(test_cases):
        assert abs(Solution().trimMean(list(arr)) - expected) < 1e-5
