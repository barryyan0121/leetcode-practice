"""3769. 二进制反射排序"""


class Solution:
    def sortByReflection(self, nums: list[int]) -> list[int]:
        return sorted(nums, key=lambda x: (int(bin(x)[2:][::-1], 2), x))


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([4, 5, 4], [4, 4, 5]),
        ([3, 6, 5, 8], [8, 3, 6, 5]),
        ([1, 2, 3], [1, 2, 3]),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = sol.sortByReflection(nums)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
