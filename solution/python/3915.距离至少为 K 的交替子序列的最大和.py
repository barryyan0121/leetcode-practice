"""3915. 距离至少为 K 的交替子序列的最大和"""


class Solution:
    def maxAlternatingSum(self, nums: list[int], k: int) -> int:
        n = len(nums)
        vals = sorted(set(nums))
        m = len(vals)
        rank = {v: i + 1 for i, v in enumerate(vals)}

        bit_down = [0] * (m + 1)
        bit_up = [0] * (m + 1)

        def update_prefix(bit: list[int], idx: int, val: int) -> None:
            while idx <= m:
                if val > bit[idx]:
                    bit[idx] = val
                idx += idx & -idx

        def query_prefix(bit: list[int], idx: int) -> int:
            res = 0
            while idx > 0:
                if bit[idx] > res:
                    res = bit[idx]
                idx -= idx & -idx
            return res

        up = [0] * n
        down = [0] * n
        ans = 0
        for i, x in enumerate(nums):
            if i >= k:
                j = i - k
                rj = rank[nums[j]]
                update_prefix(bit_down, rj, down[j])
                update_prefix(bit_up, m - rj + 1, up[j])

            ri = rank[x]
            up[i] = x + query_prefix(bit_down, ri - 1)
            down[i] = x + query_prefix(bit_up, m - ri)
            if up[i] > ans:
                ans = up[i]
            if down[i] > ans:
                ans = down[i]
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([5, 4, 2], 2, 7),
        ([3, 5, 4, 2, 4], 1, 14),
        ([5], 1, 5),
        ([1, 2, 3, 4], 1, 7),
    ]
    for idx, (nums, k, expected) in enumerate(test_cases):
        result = sol.maxAlternatingSum(nums, k)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
