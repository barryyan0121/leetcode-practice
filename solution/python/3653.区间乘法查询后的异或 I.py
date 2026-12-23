"""3653. 区间乘法查询后的异或 I"""


class Solution:
    def xorAfterQueries(self, nums: list[int], queries: list[list[int]]) -> int:
        mod = 10**9 + 7
        for l, r, k, v in queries:
            idx = l
            while idx <= r:
                nums[idx] = (nums[idx] * v) % mod
                idx += k
        ans = 0
        for x in nums:
            ans ^= x
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([1, 1, 1], [[0, 2, 1, 4]], 4),
        ([2, 3, 1, 5, 4], [[1, 4, 2, 3], [0, 2, 1, 2]], 31),
    ]
    for idx, (nums, queries, expected) in enumerate(test_cases):
        result = solution.xorAfterQueries(nums[:], queries)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
