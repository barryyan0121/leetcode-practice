"""3948. 字典序最大的 MEX 数组"""

from typing import List


class Solution:
    def maximumMEX(self, nums: List[int]) -> List[int]:
        n = len(nums)
        cnt = [0] * (n + 2)
        for x in nums:
            if x <= n:
                cnt[x] += 1

        cur_mex = 0
        while cnt[cur_mex] > 0:
            cur_mex += 1

        res: list[int] = []
        i = 0
        while i < n:
            if cur_mex == 0:
                res.extend([0] * (n - i))
                break
            target = cur_mex
            seen: set[int] = set()
            j = i
            while len(seen) < target:
                x = nums[j]
                if x < target:
                    seen.add(x)
                if x <= n:
                    cnt[x] -= 1
                    if cnt[x] == 0 and x < cur_mex:
                        cur_mex = x
                j += 1
            res.append(target)
            i = j
        return res


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([0, 1, 0], [2, 1]),
        ([1, 0, 2], [3]),
        ([3, 1], [0, 0]),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = sol.maximumMEX(nums)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
