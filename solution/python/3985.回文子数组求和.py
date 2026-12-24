"""3985. 回文子数组求和"""

from typing import List


class Solution:
    def getSum(self, nums: List[int]) -> int:
        n = len(nums)
        pref = [0] * (n + 1)
        for i, x in enumerate(nums):
            pref[i + 1] = pref[i] + x

        # Manacher on sentinel-padded array
        t = [-1] * (2 * n + 1)
        for i, x in enumerate(nums):
            t[2 * i + 1] = x

        m = len(t)
        p = [0] * m
        center = 0
        right = 0
        ans = 0
        for i in range(m):
            if i < right:
                p[i] = min(right - i, p[2 * center - i])
            while (
                i - p[i] - 1 >= 0
                and i + p[i] + 1 < m
                and t[i - p[i] - 1] == t[i + p[i] + 1]
            ):
                p[i] += 1
            if i + p[i] > right:
                center = i
                right = i + p[i]
            if p[i] > 0:
                l = (i - p[i]) // 2
                r = (i + p[i]) // 2
                s = pref[r] - pref[l]
                if s > ans:
                    ans = s
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([10, 10], 20),
        ([1, 2, 3, 2, 1, 5, 6], 9),
        ([7, 1, 2, 1, 7, 3, 4, 3, 4], 18),
        ([1, 2, 3, 4, 5], 5),
        ([1000], 1000),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = sol.getSum(nums)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
