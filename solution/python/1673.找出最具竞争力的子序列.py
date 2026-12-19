"""1673. 找出最具竞争力的子序列"""


class Solution:
    def mostCompetitive(self, nums: list[int], k: int) -> list[int]:
        stack: list[int] = []
        drop = len(nums) - k
        for num in nums:
            while drop > 0 and stack and stack[-1] > num:
                stack.pop()
                drop -= 1
            stack.append(num)
        return stack[:k]


if __name__ == "__main__":
    test_cases = [
        (([3, 5, 2, 6], 2), [2, 6]),
        (([2, 4, 3, 3, 5, 4, 9, 6], 4), [2, 3, 3, 4]),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().mostCompetitive(*args) == expected
