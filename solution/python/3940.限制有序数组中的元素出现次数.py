"""3940. 限制有序数组中的元素出现次数"""


class Solution:
    def limitOccurrences(self, nums: list[int], k: int) -> list[int]:
        res: list[int] = []
        for x in nums:
            if len(res) < k or x != res[-k]:
                res.append(x)
        return res


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 1, 1, 2, 2, 3], 2, [1, 1, 2, 2, 3]),
        ([1, 2, 3], 1, [1, 2, 3]),
        ([5, 5, 5, 5], 1, [5]),
    ]
    for idx, (nums, k, expected) in enumerate(test_cases):
        result = sol.limitOccurrences(nums, k)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
