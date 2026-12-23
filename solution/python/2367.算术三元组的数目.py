"""2367. 算术三元组的数目"""


class Solution:
    def arithmeticTriplets(self, nums: list[int], diff: int) -> int:
        s = set(nums)
        return sum(1 for x in nums if (x + diff) in s and (x + 2 * diff) in s)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([0, 1, 4, 6, 7, 10], 3, 2),
        ([4, 5, 6, 7, 8, 9], 2, 2),
    ]
    for i, (nums, diff, expected) in enumerate(test_cases):
        result = sol.arithmeticTriplets(nums, diff)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
