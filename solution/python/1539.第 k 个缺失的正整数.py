"""1539. 第 k 个缺失的正整数"""


class Solution:
    def findKthPositive(self, arr: list[int], k: int) -> int:
        left, right = 0, len(arr)
        while left < right:
            mid = (left + right) // 2
            if arr[mid] - mid - 1 < k:
                left = mid + 1
            else:
                right = mid
        return left + k


if __name__ == "__main__":
    test_cases = [
        (([2, 3, 4, 7, 11], 5), 9),
        (([1, 2, 3, 4], 2), 6),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().findKthPositive(*args) == expected
