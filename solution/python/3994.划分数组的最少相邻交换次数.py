"""3994. 划分数组的最少相邻交换次数"""


class Solution:
    def minAdjacentSwaps(self, nums: list[int], a: int, b: int) -> int:
        mod = 10**9 + 7
        cnt1 = 0
        cnt2 = 0
        swaps = 0
        for x in nums:
            if x < a:
                swaps += cnt1 + cnt2
            elif x <= b:
                swaps += cnt2
                cnt1 += 1
            else:
                cnt2 += 1
        return swaps % mod


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 3, 2, 4, 5, 6], 3, 4, 1),
        ([9, 7, 5, 3], 4, 8, 5),
        ([3, 7, 5, 9], 4, 8, 0),
    ]
    for idx, (nums, a, b, expected) in enumerate(test_cases):
        result = sol.minAdjacentSwaps(nums, a, b)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
