"""1785. 构成特定和需要添加的最少元素"""


class Solution:
    def minElements(self, nums: list[int], limit: int, goal: int) -> int:
        diff = abs(goal - sum(nums))
        return (diff + limit - 1) // limit


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, -1, 1], 3, -4, 2),
        ([1, -10, 9, 1], 100, 0, 1),
    ]
    for i, (nums, limit, goal, expected) in enumerate(test_cases):
        result = sol.minElements(nums, limit, goal)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
