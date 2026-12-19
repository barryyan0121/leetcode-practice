"""1630. 等差子数组"""


class Solution:
    def checkArithmeticSubarrays(
        self, nums: list[int], l: list[int], r: list[int]
    ) -> list[bool]:
        ans: list[bool] = []
        for left, right in zip(l, r):
            sub = sorted(nums[left : right + 1])
            diff = sub[1] - sub[0]
            ans.append(
                all(sub[i] - sub[i - 1] == diff for i in range(2, len(sub)))
            )
        return ans


if __name__ == "__main__":
    test_cases = [
        (([4, 6, 5, 9, 3, 7], [0, 0, 2], [2, 3, 5]), [True, False, True]),
        (
            (
                [-12, -9, -3, -12, -6, 15, 20, -25, -20, -15, -10],
                [0, 1, 6, 4, 8, 7],
                [4, 4, 9, 7, 9, 10],
            ),
            [False, True, False, False, True, True],
        ),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().checkArithmeticSubarrays(*args) == expected
