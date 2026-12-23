"""3630. 划分数组得到最大异或运算和与运算之和"""


class Solution:
    def maximizeXorAndXor(self, nums: list[int]) -> int:
        n = len(nums)
        total_mask = 1 << n

        # Precompute subset XOR and subset AND
        sub_xor = [0] * total_mask
        sub_and = [0] * total_mask
        for mask in range(1, total_mask):
            lsb = mask & -mask
            i = lsb.bit_length() - 1
            prev = mask ^ lsb
            sub_xor[mask] = sub_xor[prev] ^ nums[i]
            sub_and[mask] = nums[i] if prev == 0 else (sub_and[prev] & nums[i])

        def max_xor_partition(rem_mask: int) -> int:
            s = sub_xor[rem_mask]
            # Maximize x + (s ^ x) = s + 2 * (x & ~s)
            inv_s = ~s
            basis: list[int] = []
            m = rem_mask
            while m:
                lsb = m & -m
                i = lsb.bit_length() - 1
                m ^= lsb
                v = nums[i] & inv_s
                for b in basis:
                    if (v ^ b) < v:
                        v ^= b
                if v:
                    basis.append(v)
                    basis.sort(reverse=True)
            best = 0
            for b in basis:
                if (best ^ b) > best:
                    best ^= b
            return s + 2 * best

        full = total_mask - 1
        ans = 0
        for b_mask in range(total_mask):
            val = sub_and[b_mask] + max_xor_partition(full ^ b_mask)
            if val > ans:
                ans = val
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([2, 3], 5),
        ([1, 3, 2], 6),
        ([2, 3, 6, 7], 15),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = solution.maximizeXorAndXor(nums)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
