"""3971. 最大总价值"""


class Solution:
    def maxTotalValue(self, value: list[int], decay: list[int], m: int) -> int:
        mod = 10**9 + 7

        def count_ge(t: int) -> int:
            total = 0
            for v, d in zip(value, decay):
                if v >= t:
                    total += (v - t) // d + 1
            return total

        lo, hi = 1, max(value) + 1
        while lo < hi:
            mid = (lo + hi) // 2
            if count_ge(mid) >= m:
                lo = mid + 1
            else:
                hi = mid

        # lo is the smallest threshold with count_ge(lo) < m
        # All terms >= lo are strictly taken; remaining filled with (lo - 1) if lo > 1
        ans = 0
        used = 0
        for v, d in zip(value, decay):
            if v >= lo:
                c = (v - lo) // d + 1
                used += c
                ans = (ans + c * v - d * c * (c - 1) // 2) % mod

        if lo > 1 and used < m:
            ans = (ans + (m - used) * (lo - 1)) % mod
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([6, 5, 4], [2, 1, 1], 4, 19),
        ([7, 2, 2], [3, 2, 1], 2, 11),
        ([4, 3], [5, 4], 5, 7),
    ]
    for idx, (value, decay, m, expected) in enumerate(test_cases):
        result = sol.maxTotalValue(value, decay, m)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
