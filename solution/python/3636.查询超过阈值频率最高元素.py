"""3636. 查询超过阈值频率最高元素"""

from collections import defaultdict
from math import isqrt


class Solution:
    def subarrayMajority(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        n = len(nums)
        q_len = len(queries)
        vals = sorted(set(nums))
        comp = {v: i for i, v in enumerate(vals)}
        arr = [comp[x] for x in nums]
        m = len(vals)

        block_size = max(1, isqrt(n))
        ans = [-1] * q_len

        cnt = [0] * m
        max_cnt = 0
        min_val_idx = 0

        def add(x: int) -> None:
            nonlocal max_cnt, min_val_idx
            cnt[x] += 1
            c = cnt[x]
            if c > max_cnt or (c == max_cnt and x < min_val_idx):
                max_cnt = c
                min_val_idx = x

        # Separate queries within the same block vs across blocks
        buckets: dict[int, list[tuple[int, int, int, int]]] = defaultdict(list)
        for q_idx, (l, r, thresh) in enumerate(queries):
            bl = l // block_size
            br = r // block_size
            if bl == br:
                for i in range(l, r + 1):
                    add(arr[i])
                if max_cnt >= thresh:
                    ans[q_idx] = vals[min_val_idx]
                for i in range(l, r + 1):
                    cnt[arr[i]] = 0
                max_cnt = 0
                min_val_idx = 0
            else:
                buckets[bl].append((r, l, thresh, q_idx))

        for bl, qlist in buckets.items():
            qlist.sort()
            border = (bl + 1) * block_size
            r_ptr = border
            for r, l, thresh, q_idx in qlist:
                while r_ptr <= r:
                    add(arr[r_ptr])
                    r_ptr += 1
                saved_cnt, saved_idx = max_cnt, min_val_idx
                for i in range(border - 1, l - 1, -1):
                    add(arr[i])
                if max_cnt >= thresh:
                    ans[q_idx] = vals[min_val_idx]
                for i in range(l, border):
                    cnt[arr[i]] -= 1
                max_cnt, min_val_idx = saved_cnt, saved_idx
            for i in range(border, r_ptr):
                cnt[arr[i]] = 0
            max_cnt = 0
            min_val_idx = 0

        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([1, 1, 2, 2, 1, 1], [[0, 5, 4], [0, 3, 3], [2, 3, 2]], [1, -1, 2]),
        (
            [3, 2, 3, 2, 3, 2, 3],
            [[0, 6, 4], [1, 5, 2], [2, 4, 1], [3, 3, 1]],
            [3, 2, 3, 2],
        ),
    ]
    for idx, (nums, queries, expected) in enumerate(test_cases):
        result = solution.subarrayMajority(nums, queries)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
