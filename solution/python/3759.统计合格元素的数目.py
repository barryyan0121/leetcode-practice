"""3759. 统计合格元素的数目"""

from bisect import bisect_right


class Solution:
    def countElements(self, nums: list[int], k: int) -> int:
        if k == 0:
            return len(nums)
        arr = sorted(nums)
        n = len(arr)
        ans = 0
        for x in arr:
            if n - bisect_right(arr, x) >= k:
                ans += 1
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([3, 1, 2], 1, 2),
        ([5, 5, 5], 2, 0),
        ([1, 2, 3], 0, 3),
    ]
    for i, (nums, k, expected) in enumerate(test_cases):
        result = sol.countElements(nums, k)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
