"""1437. 是否所有 1 都至少相隔 k 个元素"""


class Solution:
    def kLengthApart(self, nums: list[int], k: int) -> bool:
        prev = -1
        for i, val in enumerate(nums):
            if val == 1:
                if prev != -1 and i - prev - 1 < k:
                    return False
                prev = i
        return True


if __name__ == "__main__":
    test_cases = [
        (([1, 0, 0, 0, 1, 0, 0, 1], 2), True),
        (([1, 0, 0, 1, 0, 1], 2), False),
        (([1, 1, 1, 1, 1], 0), True),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().kLengthApart(*args) == expected
