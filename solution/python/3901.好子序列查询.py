"""3901. 好子序列查询"""

from math import gcd


class Solution:
    def countGoodSubseq(
        self, nums: list[int], p: int, queries: list[list[int]]
    ) -> int:
        n = len(nums)
        size = 1
        while size < n:
            size <<= 1
        tree = [0] * (2 * size)
        cnt_mult = 0
        for i, x in enumerate(nums):
            if x % p == 0:
                tree[size + i] = x // p
                cnt_mult += 1
        for i in range(size - 1, 0, -1):
            tree[i] = gcd(tree[2 * i], tree[2 * i + 1])

        def update(idx: int, val: int) -> None:
            pos = size + idx
            tree[pos] = val
            pos >>= 1
            while pos:
                tree[pos] = gcd(tree[2 * pos], tree[2 * pos + 1])
                pos >>= 1

        ans = 0
        for idx, val in queries:
            old_div = tree[size + idx] > 0
            new_div = val % p == 0
            if old_div and not new_div:
                cnt_mult -= 1
            elif not old_div and new_div:
                cnt_mult += 1
            update(idx, val // p if new_div else 0)

            if tree[1] == 1:
                if cnt_mult < n or n >= 8:
                    ans += 1
                else:
                    for skip in range(n):
                        g = 0
                        for j in range(n):
                            if j != skip:
                                g = gcd(g, tree[size + j])
                        if g == 1:
                            ans += 1
                            break
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([4, 8, 12, 16], 2, [[0, 3], [2, 6]], 1),
        ([4, 5, 7, 8], 3, [[0, 6], [1, 9], [2, 3]], 2),
        ([5, 7, 9], 2, [[1, 4], [2, 8]], 0),
        ([2, 3], 1, [[0, 2], [1, 1]], 1),
    ]
    for idx, (nums, p, queries, expected) in enumerate(test_cases):
        result = sol.countGoodSubseq(nums[:], p, queries)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
