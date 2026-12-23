"""3911. 移除子数组元素后第 K 小偶数"""

from bisect import bisect_left, bisect_right


class Solution:
    def kthRemainingInteger(
        self, nums: list[int], queries: list[list[int]]
    ) -> list[int]:
        even_idx: list[int] = []
        evens: list[int] = []
        for i, x in enumerate(nums):
            if x % 2 == 0:
                even_idx.append(i)
                evens.append(x)

        ans: list[int] = []
        for l, r, k in queries:
            lo = bisect_left(even_idx, l)
            hi = bisect_right(even_idx, r)
            left, right = 0, hi - lo
            while left < right:
                mid = (left + right) // 2
                if evens[lo + mid] > 2 * (k + mid):
                    right = mid
                else:
                    left = mid + 1
            ans.append(2 * (k + left))
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 4, 7], [[0, 2, 1], [1, 1, 2], [0, 0, 3]], [2, 6, 6]),
        ([2, 5, 8], [[0, 1, 2], [1, 2, 1], [0, 2, 4]], [6, 2, 12]),
        ([3, 6], [[0, 1, 1], [1, 1, 3]], [2, 8]),
    ]
    for idx, (nums, queries, expected) in enumerate(test_cases):
        result = sol.kthRemainingInteger(nums, queries)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
