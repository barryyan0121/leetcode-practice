"""1590. 使数组和能被 P 整除"""


class Solution:
    def minSubarray(self, nums: list[int], p: int) -> int:
        rem = sum(nums) % p
        if rem == 0:
            return 0

        n = len(nums)
        best = n
        prefix = 0
        last_seen: dict[int, int] = {0: -1}

        for i, num in enumerate(nums):
            prefix = (prefix + num) % p
            target = (prefix - rem) % p
            if target in last_seen:
                best = min(best, i - last_seen[target])
            last_seen[prefix] = i

        return best if best < n else -1


if __name__ == "__main__":
    test_cases = [
        (([3, 1, 4, 2], 6), 1),
        (([6, 3, 5, 2], 9), 2),
        (([1, 2, 3], 3), 0),
        (([1, 2, 3], 7), -1),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().minSubarray(*args) == expected
