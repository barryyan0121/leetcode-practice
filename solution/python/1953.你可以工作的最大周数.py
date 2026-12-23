"""1953. 你可以工作的最大周数"""


class Solution:
    def numberOfWeeks(self, milestones: list[int]) -> int:
        mx = max(milestones)
        total = sum(milestones)
        rest = total - mx
        if mx > rest + 1:
            return 2 * rest + 1
        return total


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 2, 3], 6),
        ([5, 2, 1], 7),
    ]
    for i, (milestones, expected) in enumerate(test_cases):
        result = sol.numberOfWeeks(milestones)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
