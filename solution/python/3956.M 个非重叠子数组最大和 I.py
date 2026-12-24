"""3956. M 个非重叠子数组最大和 I"""

from typing import List

from collections import deque


def _solve_max_m_subarrays(nums: list[int], m: int, l: int, r: int) -> int:
    n = len(nums)
    pref = [0] * (n + 1)
    for i, x in enumerate(nums):
        pref[i + 1] = pref[i] + x

    def solve_with_penalty(penalty: int) -> tuple[int, int]:
        dp_val = [0] * (n + 1)
        dp_cnt = [0] * (n + 1)
        dq: deque[int] = deque()
        for i in range(1, n + 1):
            if i >= l:
                j = i - l
                cand_v = dp_val[j] - pref[j]
                cand_c = dp_cnt[j]
                while dq:
                    last = dq[-1]
                    last_v = dp_val[last] - pref[last]
                    if last_v < cand_v or (last_v == cand_v and dp_cnt[last] >= cand_c):
                        dq.pop()
                    else:
                        break
                dq.append(j)
            while dq and dq[0] < i - r:
                dq.popleft()

            best_v = dp_val[i - 1]
            best_c = dp_cnt[i - 1]
            if dq:
                j = dq[0]
                v = dp_val[j] - pref[j] + pref[i] - penalty
                c = dp_cnt[j] + 1
                if v > best_v or (v == best_v and c < best_c):
                    best_v = v
                    best_c = c
            dp_val[i] = best_v
            dp_cnt[i] = best_c
        return dp_val[n], dp_cnt[n]

    val0, cnt0 = solve_with_penalty(0)
    if cnt0 == 0:
        # All valid subarrays have sum <= 0; must pick at least one
        best = -(10**30)
        dq: deque[int] = deque()
        for i in range(l, n + 1):
            j = i - l
            while dq and pref[dq[-1]] >= pref[j]:
                dq.pop()
            dq.append(j)
            while dq and dq[0] < i - r:
                dq.popleft()
            cur = pref[i] - pref[dq[0]]
            if cur > best:
                best = cur
        return best

    if cnt0 <= m:
        return val0

    lo = 0
    hi = sum(x for x in nums if x > 0) + 1
    while lo < hi:
        mid = (lo + hi) // 2
        _, cnt = solve_with_penalty(mid)
        if cnt <= m:
            hi = mid
        else:
            lo = mid + 1
    val, _ = solve_with_penalty(lo)
    return val + m * lo


class Solution:
    def maximumSum(self, nums: List[int], m: int, l: int, r: int) -> int:
        return _solve_max_m_subarrays(nums, m, l, r)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([4, 1, -5, 2], 2, 1, 3, 7),
        ([1, 0, 3, 4], 2, 1, 2, 8),
        ([-1, 7, -4], 1, 2, 3, 6),
        ([-3, -4, -1], 2, 1, 2, -1),
    ]
    for idx, (nums, m, l, r, expected) in enumerate(test_cases):
        result = sol.maximumSum(nums, m, l, r)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
