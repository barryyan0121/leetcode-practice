"""1658. 将 x 减到 0 的最小操作数"""


class Solution:
    def minOperations(self, nums: list[int], x: int) -> int:
        target = sum(nums) - x
        if target < 0:
            return -1
        if target == 0:
            return len(nums)

        best = -1
        cur = 0
        left = 0
        for right, val in enumerate(nums):
            cur += val
            while cur > target and left <= right:
                cur -= nums[left]
                left += 1
            if cur == target:
                best = max(best, right - left + 1)

        return len(nums) - best if best != -1 else -1


if __name__ == "__main__":
    test_cases = [
        (([1, 1, 4, 2, 3], 5), 2),
        (([5, 6, 7, 8, 9], 4), -1),
        (([3, 2, 20, 1, 1, 3], 10), 5),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().minOperations(*args) == expected
