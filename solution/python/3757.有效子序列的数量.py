"""3757. 有效子序列的数量"""


class Solution:
    def countEffective(self, nums: list[int]) -> int:
        mod = 10**9 + 7
        full_or = 0
        for x in nums:
            full_or |= x

        bits = [b for b in range(full_or.bit_length()) if (full_or >> b) & 1]
        m = len(bits)
        size = 1 << m
        cnt = [0] * size

        for x in nums:
            mask = 0
            for idx, b in enumerate(bits):
                if (x >> b) & 1:
                    mask |= 1 << idx
            cnt[mask] += 1

        # SOS DP: cnt[mask] = count of nums whose compressed mask is a submask of mask
        for i in range(m):
            step = 1 << i
            for mask in range(size):
                if mask & step:
                    cnt[mask] += cnt[mask ^ step]

        n = len(nums)
        pow2 = [1] * (n + 1)
        for i in range(1, n + 1):
            pow2[i] = (pow2[i - 1] * 2) % mod

        full_mask = size - 1
        same_or = 0
        for mask in range(size):
            if (m - mask.bit_count()) % 2 == 0:
                same_or = (same_or + pow2[cnt[mask]]) % mod
            else:
                same_or = (same_or - pow2[cnt[mask]]) % mod

        return (pow2[n] - same_or) % mod


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 2, 3], 3),
        ([7, 4, 6], 4),
        ([8, 8], 1),
        ([2, 2, 1], 5),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.countEffective(nums)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
