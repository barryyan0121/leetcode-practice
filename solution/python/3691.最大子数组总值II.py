"""3691. 最大子数组总值II"""

import heapq


class Solution:
    def maxTotalValue(self, nums: list[int], k: int) -> int:
        n = len(nums)
        log = n.bit_length()
        st_min = [nums[:]]
        st_max = [nums[:]]

        for j in range(1, log):
            step = 1 << (j - 1)
            prev_min = st_min[j - 1]
            prev_max = st_max[j - 1]
            length = n - (1 << j) + 1
            cur_min = [0] * length
            cur_max = [0] * length
            for i in range(length):
                a, b = prev_min[i], prev_min[i + step]
                cur_min[i] = a if a < b else b
                a, b = prev_max[i], prev_max[i + step]
                cur_max[i] = a if a > b else b
            st_min.append(cur_min)
            st_max.append(cur_max)

        def query(l: int, r: int) -> int:
            j = (r - l + 1).bit_length() - 1
            span = 1 << j
            mx1, mx2 = st_max[j][l], st_max[j][r - span + 1]
            mn1, mn2 = st_min[j][l], st_min[j][r - span + 1]
            mx = mx1 if mx1 > mx2 else mx2
            mn = mn1 if mn1 < mn2 else mn2
            return mx - mn

        # Push all (l=0, r) subarrays; as we pop (l, r), push (l+1, r)
        # Since value(l, r) is monotonically non-increasing as l increases.
        heap = []
        for r in range(n):
            val = query(0, r)
            heap.append((-val, 0, r))
        heapq.heapify(heap)

        ans = 0
        for _ in range(k):
            neg_val, l, r = heapq.heappop(heap)
            ans -= neg_val
            if l + 1 <= r:
                val = query(l + 1, r)
                heapq.heappush(heap, (-val, l + 1, r))

        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 3, 2], 2, 4),
        ([4, 2, 5, 1], 3, 12),
    ]
    for i, (nums, k, expected) in enumerate(test_cases):
        result = sol.maxTotalValue(nums, k)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
