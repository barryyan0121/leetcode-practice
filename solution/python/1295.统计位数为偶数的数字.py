"""1295. 统计位数为偶数的数字"""


class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        return sum(1 for num in nums if len(str(num)) % 2 == 0)


if __name__ == "__main__":
    test_cases = [
        ([12, 345, 2, 6, 7896], 2),
        ([555, 901, 482, 1771], 1),
    ]
    for _, (nums, expected) in enumerate(test_cases):
        assert Solution().findNumbers(nums) == expected
