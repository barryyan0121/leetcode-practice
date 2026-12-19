"""1671. 得到山形数组的最少删除次数"""

from bisect import bisect_left


class Solution:
    def minimumMountainRemovals(self, nums: list[int]) -> int:
        n = len(nums)

        def lis_lengths(arr: list[int]) -> list[int]:
            tails: list[int] = []
            res = [0] * len(arr)
            for i, val in enumerate(arr):
                idx = bisect_left(tails, val)
                if idx == len(tails):
                    tails.append(val)
                else:
                    tails[idx] = val
                res[i] = idx + 1
            return res

        left = lis_lengths(nums)
        right = lis_lengths(nums[::-1])[::-1]

        best_mountain = 0
        for i in range(1, n - 1):
            if left[i] > 1 and right[i] > 1:
                best_mountain = max(best_mountain, left[i] + right[i] - 1)
        return n - best_mountain


if __name__ == "__main__":
    test_cases = [
        ([1, 3, 1], 0),
        ([2, 1, 1, 5, 6, 2, 3, 1], 3),
    ]
    for _, (nums, expected) in enumerate(test_cases):
        assert Solution().minimumMountainRemovals(nums) == expected
