"""3655. 区间乘法查询后的异或 II"""

from collections import defaultdict
from math import isqrt


class Solution:
    def xorAfterQueries(self, nums: list[int], queries: list[list[int]]) -> int:
        mod = 10**9 + 7
        n = len(nums)
        threshold = max(1, isqrt(n))
        small: dict[int, list[tuple[int, int, int]]] = defaultdict(list)

        for l, r, k, v in queries:
            if k >= threshold:
                idx = l
                while idx <= r:
                    nums[idx] = (nums[idx] * v) % mod
                    idx += k
            else:
                small[k].append((l, r, v))

        for k, qlist in small.items():
            dif = [1] * (n + k)
            for l, r, v in qlist:
                dif[l] = (dif[l] * v) % mod
                end = l + ((r - l) // k + 1) * k
                dif[end] = (dif[end] * pow(v, mod - 2, mod)) % mod
            for i in range(k, n):
                dif[i] = (dif[i] * dif[i - k]) % mod
            for i in range(n):
                nums[i] = (nums[i] * dif[i]) % mod

        ans = 0
        for x in nums:
            ans ^= x
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([1, 1, 1], [[0, 2, 1, 4]], 4),
        ([2, 3, 1, 5, 4], [[1, 4, 2, 3], [0, 2, 1, 2]], 31),
    ]
    for idx, (nums, queries, expected) in enumerate(test_cases):
        result = solution.xorAfterQueries(nums[:], queries)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
