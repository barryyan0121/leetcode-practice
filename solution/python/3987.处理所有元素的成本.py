"""3987. 处理所有元素的成本"""


class Solution:
    def minimumCost(self, nums: list[int], k: int) -> int:
        mod = 10**9 + 7
        total = sum(nums)
        ops = (total - 1) // k
        return (ops * (ops + 1) // 2) % mod


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 2, 3, 4], 4, 3),
        ([1, 1, 7, 14], 4, 15),
        ([1, 2, 3, 4], 10, 0),
    ]
    for idx, (nums, k, expected) in enumerate(test_cases):
        result = sol.minimumCost(nums, k)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
