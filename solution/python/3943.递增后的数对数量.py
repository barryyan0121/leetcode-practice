"""3943. 递增后的数对数量"""

from collections import Counter


class Solution:
    def numberOfPairs(
        self, nums1: list[int], nums2: list[int], queries: list[list[int]]
    ) -> list[int]:
        n = len(nums2)
        arr = nums2[:]
        bsz = 250
        num_blocks = (n + bsz - 1) // bsz
        lazy = [0] * num_blocks
        blocks: list[dict[int, int]] = [{} for _ in range(num_blocks)]
        for i, v in enumerate(arr):
            b = i // bsz
            blocks[b][v] = blocks[b].get(v, 0) + 1

        c1 = list(Counter(nums1).items())
        ans: list[int] = []

        for q in queries:
            if q[0] == 1:
                _, l, r, val = q
                bl = l // bsz
                br = r // bsz
                if bl == br:
                    cnt = blocks[bl]
                    for i in range(l, r + 1):
                        old = arr[i]
                        cnt[old] -= 1
                        if cnt[old] == 0:
                            del cnt[old]
                        nv = old + val
                        arr[i] = nv
                        cnt[nv] = cnt.get(nv, 0) + 1
                else:
                    cnt = blocks[bl]
                    for i in range(l, (bl + 1) * bsz):
                        old = arr[i]
                        cnt[old] -= 1
                        if cnt[old] == 0:
                            del cnt[old]
                        nv = old + val
                        arr[i] = nv
                        cnt[nv] = cnt.get(nv, 0) + 1
                    for b in range(bl + 1, br):
                        lazy[b] += val
                    cnt = blocks[br]
                    for i in range(br * bsz, r + 1):
                        old = arr[i]
                        cnt[old] -= 1
                        if cnt[old] == 0:
                            del cnt[old]
                        nv = old + val
                        arr[i] = nv
                        cnt[nv] = cnt.get(nv, 0) + 1
            else:
                tot = q[1]
                total_pairs = 0
                for a, mult in c1:
                    target = tot - a
                    c = 0
                    for b in range(num_blocks):
                        c += blocks[b].get(target - lazy[b], 0)
                    total_pairs += mult * c
                ans.append(total_pairs)
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 2], [3, 4], [[2, 5], [1, 0, 0, 2], [2, 5]], [2, 1]),
        ([1, 1], [2, 2, 3], [[2, 4], [1, 0, 1, 1], [2, 4]], [2, 6]),
        ([2, 5, 8, 4], [1, 3, 8], [[2, 9], [1, 1, 2, 1], [2, 10]], [1, 0]),
    ]
    for idx, (nums1, nums2, queries, expected) in enumerate(test_cases):
        result = sol.numberOfPairs(nums1, nums2, queries)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
