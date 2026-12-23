"""2032. 至少在两个数组中出现的值"""


class Solution:
    def twoOutOfThree(
        self, nums1: list[int], nums2: list[int], nums3: list[int]
    ) -> list[int]:
        s1, s2, s3 = set(nums1), set(nums2), set(nums3)
        return list((s1 & s2) | (s2 & s3) | (s1 & s3))


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 1, 3, 2], [2, 3], [3], {2, 3}),
        ([3, 1], [2, 3], [1, 2], {1, 2, 3}),
        ([1, 2, 2], [4, 3, 3], [5], set()),
    ]
    for i, (n1, n2, n3, expected) in enumerate(test_cases):
        result = set(sol.twoOutOfThree(n1, n2, n3))
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
