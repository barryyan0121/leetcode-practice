"""2441. 与对应负数同时存在的最大正整数"""


class Solution:
    def findMaxK(self, nums: list[int]) -> int:
        s = set(nums)
        ans = -1
        for x in s:
            if x > ans and -x in s:
                ans = x
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([-1, 2, -3, 3], 3),
        ([-1, 10, 6, 7, -7, 1], 7),
        ([-10, 8, 6, 7, -2, -3], -1),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.findMaxK(nums)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
