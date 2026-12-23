"""2542. 最大子序列的分数"""

import heapq


class Solution:
    def maxScore(self, nums1: list[int], nums2: list[int], k: int) -> int:
        pairs = sorted(zip(nums2, nums1), reverse=True)
        heap: list[int] = []
        total = 0
        ans = 0
        for b, a in pairs:
            heapq.heappush(heap, a)
            total += a
            if len(heap) > k:
                total -= heapq.heappop(heap)
            if len(heap) == k:
                ans = max(ans, total * b)
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([1, 3, 3, 2], [2, 1, 3, 4], 3, 12),
        ([4, 2, 3, 1, 1], [7, 5, 10, 9, 6], 1, 30),
    ]
    for idx, (nums1, nums2, k, expected) in enumerate(test_cases):
        result = solution.maxScore(nums1, nums2, k)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
