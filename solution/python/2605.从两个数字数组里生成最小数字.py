"""2605. 从两个数字数组里生成最小数字"""


class Solution:
    def minNumber(self, nums1: list[int], nums2: list[int]) -> int:
        common = set(nums1) & set(nums2)
        if common:
            return min(common)
        a, b = min(nums1), min(nums2)
        return min(a * 10 + b, b * 10 + a)


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([4, 1, 3], [5, 7], 15),
        ([3, 5, 2, 6], [3, 1, 7], 3),
    ]
    for idx, (nums1, nums2, expected) in enumerate(test_cases):
        result = solution.minNumber(nums1, nums2)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
