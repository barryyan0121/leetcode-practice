"""2569. 更新数组后处理求和查询"""


class Solution:
    def handleQuery(
        self, nums1: list[int], nums2: list[int], queries: list[list[int]]
    ) -> list[int]:
        n = len(nums1)
        cnt = [0] * (4 * n)
        flip = [False] * (4 * n)

        def build(o: int, l: int, r: int) -> None:
            if l == r:
                cnt[o] = nums1[l]
                return
            m = (l + r) // 2
            build(o * 2, l, m)
            build(o * 2 + 1, m + 1, r)
            cnt[o] = cnt[o * 2] + cnt[o * 2 + 1]

        def do_flip(o: int, l: int, r: int) -> None:
            cnt[o] = (r - l + 1) - cnt[o]
            flip[o] = not flip[o]

        def update(o: int, l: int, r: int, ql: int, qr: int) -> None:
            if ql <= l and r <= qr:
                do_flip(o, l, r)
                return
            m = (l + r) // 2
            if flip[o]:
                do_flip(o * 2, l, m)
                do_flip(o * 2 + 1, m + 1, r)
                flip[o] = False
            if ql <= m:
                update(o * 2, l, m, ql, qr)
            if qr > m:
                update(o * 2 + 1, m + 1, r, ql, qr)
            cnt[o] = cnt[o * 2] + cnt[o * 2 + 1]

        build(1, 0, n - 1)
        total = sum(nums2)
        ans: list[int] = []
        for qtype, l, r in queries:
            if qtype == 1:
                update(1, 0, n - 1, l, r)
            elif qtype == 2:
                total += cnt[1] * l
            else:
                ans.append(total)
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([1, 0, 1], [0, 0, 0], [[1, 1, 1], [2, 1, 0], [3, 0, 0]], [3]),
        ([1], [5], [[2, 0, 0], [3, 0, 0]], [5]),
    ]
    for idx, (nums1, nums2, queries, expected) in enumerate(test_cases):
        result = solution.handleQuery(nums1, nums2, queries)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
