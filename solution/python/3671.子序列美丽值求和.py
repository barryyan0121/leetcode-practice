"""3671. 子序列美丽值求和"""


class Solution:
    def totalBeauty(self, nums: list[int]) -> int:
        mod = 10**9 + 7
        mx = max(nums)

        lists: list[list[int]] = [[] for _ in range(mx + 1)]
        for x in nums:
            i = 1
            while i * i <= x:
                if x % i == 0:
                    lists[i].append(x)
                    if i * i != x:
                        lists[x // i].append(x)
                i += 1

        g = [0] * (mx + 1)
        for d in range(1, mx + 1):
            arr = lists[d]
            if not arr:
                continue
            size = mx // d
            bit = [0] * (size + 1)
            total = 0
            for x in arr:
                idx = x // d
                s = 1
                j = idx - 1
                while j > 0:
                    s += bit[j]
                    j -= j & -j
                s %= mod
                total = (total + s) % mod
                j = idx
                while j <= size:
                    bit[j] = (bit[j] + s) % mod
                    j += j & -j
            g[d] = total

        f = [0] * (mx + 1)
        ans = 0
        for d in range(mx, 0, -1):
            if g[d] == 0:
                continue
            val = g[d]
            for mult in range(2 * d, mx + 1, d):
                val = (val - f[mult]) % mod
            f[d] = val
            ans = (ans + d * val) % mod

        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 2, 3], 10),
        ([4, 6], 12),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.totalBeauty(nums)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
