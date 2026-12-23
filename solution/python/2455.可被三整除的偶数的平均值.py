"""2455. 可被三整除的偶数的平均值"""


class Solution:
    def averageValue(self, nums: list[int]) -> int:
        vals = [x for x in nums if x % 6 == 0]
        return sum(vals) // len(vals) if vals else 0


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 3, 6, 10, 12, 15], 9),
        ([1, 2, 4, 7, 10], 0),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.averageValue(nums)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
