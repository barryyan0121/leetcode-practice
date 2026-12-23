"""3920. 删除元素后最大固定点数目"""

from bisect import bisect_left


class Solution:
    def maxFixedPoints(self, nums: list[int]) -> int:
        pairs = [(i - v, v) for i, v in enumerate(nums) if 0 <= v <= i]
        pairs.sort()
        tails: list[int] = []
        for _, v in pairs:
            pos = bisect_left(tails, v)
            if pos == len(tails):
                tails.append(v)
            else:
                tails[pos] = v
        return len(tails)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([0, 2, 1], 2),
        ([3, 1, 2], 2),
        ([1, 0, 1, 2], 3),
        ([5, 5, 5], 0),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = sol.maxFixedPoints(nums)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
