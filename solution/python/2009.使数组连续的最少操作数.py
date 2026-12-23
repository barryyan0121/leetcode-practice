"""2009. 使数组连续的最少操作数"""


class Solution:
    def minOperations(self, nums: list[int]) -> int:
        n = len(nums)
        arr = sorted(set(nums))
        m = len(arr)
        right = 0
        max_keep = 0
        for left in range(m):
            while right < m and arr[right] <= arr[left] + n - 1:
                right += 1
            if right - left > max_keep:
                max_keep = right - left
        return n - max_keep


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([4, 2, 5, 3], 0),
        ([1, 2, 3, 5, 6], 1),
        ([1, 10, 100, 1000], 3),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.minOperations(nums)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
