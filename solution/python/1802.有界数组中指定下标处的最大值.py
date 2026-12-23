"""1802. 有界数组中指定下标处的最大值"""


class Solution:
    def maxValue(self, n: int, index: int, maxSum: int) -> int:
        def side_sum(peak: int, length: int) -> int:
            if length == 0:
                return 0
            if peak - 1 >= length:
                return (peak - 1 + peak - length) * length // 2
            return (peak - 1) * peak // 2 + (length - (peak - 1))

        def min_total(peak: int) -> int:
            return peak + side_sum(peak, index) + side_sum(peak, n - 1 - index)

        left, right = 1, maxSum
        while left < right:
            mid = (left + right + 1) // 2
            if min_total(mid) <= maxSum:
                left = mid
            else:
                right = mid - 1
        return left


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (4, 2, 6, 2),
        (6, 1, 10, 3),
        (3, 2, 18, 7),
    ]
    for i, (n, index, max_sum, expected) in enumerate(test_cases):
        result = sol.maxValue(n, index, max_sum)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
