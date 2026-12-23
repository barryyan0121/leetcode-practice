"""2386. 找出数组的第 K 大和"""

import heapq


class Solution:
    def kSum(self, nums: list[int], k: int) -> int:
        max_sum = 0
        abs_nums: list[int] = []
        for x in nums:
            if x >= 0:
                max_sum += x
                abs_nums.append(x)
            else:
                abs_nums.append(-x)
        abs_nums.sort()

        if k == 1:
            return max_sum

        heap: list[tuple[int, int]] = [(abs_nums[0], 0)]
        sub = 0
        n = len(abs_nums)
        for _ in range(k - 1):
            sub, i = heapq.heappop(heap)
            if i + 1 < n:
                heapq.heappush(heap, (sub + abs_nums[i + 1], i + 1))
                heapq.heappush(heap, (sub - abs_nums[i] + abs_nums[i + 1], i + 1))
        return max_sum - sub


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([2, 4, -2], 5, 2),
        ([1, -2, 3, 4, -10, 12], 16, 10),
    ]
    for i, (nums, k, expected) in enumerate(test_cases):
        result = sol.kSum(nums, k)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
