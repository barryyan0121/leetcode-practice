"""2735. 收集巧克力"""


class Solution:
    def minCost(self, nums: list[int], x: int) -> int:
        n = len(nums)
        min_cost = nums[:]
        ans = sum(min_cost)
        for k in range(1, n):
            for i in range(n):
                min_cost[i] = min(min_cost[i], nums[(i + k) % n])
            ans = min(ans, k * x + sum(min_cost))
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([20, 1, 15], 5, 13),
        ([1, 2, 3], 4, 6),
    ]
    for idx, (nums, x, expected) in enumerate(test_cases):
        result = solution.minCost(nums, x)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
