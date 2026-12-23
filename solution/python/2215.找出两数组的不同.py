"""2215. 找出两数组的不同"""


class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        s1, s2 = set(nums1), set(nums2)
        return [list(s1 - s2), list(s2 - s1)]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 2, 3], [2, 4, 6], [{1, 3}, {4, 6}]),
        ([1, 2, 3, 3], [1, 1, 2, 2], [{3}, set()]),
    ]
    for i, (n1, n2, expected) in enumerate(test_cases):
        result = [set(part) for part in sol.findDifference(n1, n2)]
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
