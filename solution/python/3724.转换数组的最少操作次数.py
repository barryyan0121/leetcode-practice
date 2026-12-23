"""3724. 转换数组的最少操作次数"""


class Solution:
    def minOperations(self, nums1: list[int], nums2: list[int]) -> int:
        base = 0
        target = nums2[-1]
        best_extra = float("inf")
        for a, b in zip(nums1, nums2):
            base += abs(a - b)
            lo, hi = (a, b) if a <= b else (b, a)
            if lo <= target <= hi:
                extra = 0
            elif target < lo:
                extra = lo - target
            else:
                extra = target - hi
            if extra < best_extra:
                best_extra = extra
        return base + 1 + int(best_extra)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([2, 8], [1, 7, 3], 4),
        ([1, 3, 6], [2, 4, 5, 3], 4),
        ([2], [3, 4], 3),
    ]
    for i, (nums1, nums2, expected) in enumerate(test_cases):
        result = sol.minOperations(nums1, nums2)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
