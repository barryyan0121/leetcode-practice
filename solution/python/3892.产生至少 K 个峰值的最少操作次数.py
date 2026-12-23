"""3892. 产生至少 K 个峰值的最少操作次数"""

import heapq


class Solution:
    def minOperations(self, nums: list[int], k: int) -> int:
        n = len(nums)
        if k == 0:
            return 0
        if k > n // 2:
            return -1

        val = [
            max(0, max(nums[(i - 1) % n], nums[(i + 1) % n]) + 1 - nums[i])
            for i in range(n)
        ]
        left = [(i - 1) % n for i in range(n)]
        right = [(i + 1) % n for i in range(n)]
        alive = [True] * n
        heap = [(val[i], i) for i in range(n)]
        heapq.heapify(heap)

        ans = 0
        picked = 0
        while picked < k:
            v, i = heapq.heappop(heap)
            if not alive[i]:
                continue
            ans += v
            picked += 1
            if picked == k:
                break
            l = left[i]
            r = right[i]
            alive[l] = False
            alive[r] = False
            val[i] = val[l] + val[r] - v
            nl = left[l]
            nr = right[r]
            left[i] = nl
            right[i] = nr
            right[nl] = i
            left[nr] = i
            heapq.heappush(heap, (val[i], i))

        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([2, 1, 2], 1, 1),
        ([4, 5, 3, 6], 2, 0),
        ([3, 7, 3], 2, -1),
        ([1, 1], 1, 1),
        ([5, 5, 5, 5], 0, 0),
    ]
    for idx, (nums, k, expected) in enumerate(test_cases):
        result = sol.minOperations(nums, k)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
