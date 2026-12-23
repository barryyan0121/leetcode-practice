"""3768. 固定长度子数组中的最小逆序对数目"""


class Solution:
    def minInversionCount(self, nums: list[int], k: int) -> int:
        if k <= 1:
            return 0

        sorted_unique = sorted(set(nums))
        rank_map = {v: i + 1 for i, v in enumerate(sorted_unique)}
        ranks = [rank_map[v] for v in nums]
        m = len(sorted_unique)
        bit = [0] * (m + 1)

        def add(i: int, delta: int) -> None:
            while i <= m:
                bit[i] += delta
                i += i & -i

        def query(i: int) -> int:
            s = 0
            while i > 0:
                s += bit[i]
                i -= i & -i
            return s

        inv = 0
        for i in range(k):
            r = ranks[i]
            inv += i - query(r)
            add(r, 1)

        ans = inv
        for i in range(k, len(nums)):
            out_r = ranks[i - k]
            add(out_r, -1)
            inv -= query(out_r - 1)

            in_r = ranks[i]
            inv += (k - 1) - query(in_r)
            add(in_r, 1)

            if inv < ans:
                ans = inv
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([3, 1, 2, 5, 4], 3, 0),
        ([5, 3, 2, 1], 4, 6),
        ([2, 1], 1, 0),
    ]
    for idx, (nums, k, expected) in enumerate(test_cases):
        result = sol.minInversionCount(nums, k)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
