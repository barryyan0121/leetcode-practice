"""3960. 频率平衡子数组"""

from typing import List


class Solution:
    def getLength(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 1
        for l in range(n):
            if n - l <= ans:
                break
            cnt: dict[int, int] = {}
            freq_cnt: dict[int, int] = {}
            distinct = 0
            max_f = 0
            for r in range(l, n):
                x = nums[r]
                old = cnt.get(x, 0)
                if old == 0:
                    distinct += 1
                else:
                    freq_cnt[old] -= 1
                new = old + 1
                cnt[x] = new
                freq_cnt[new] = freq_cnt.get(new, 0) + 1
                if new > max_f:
                    max_f = new

                length = r - l + 1
                if length <= ans:
                    continue
                if distinct == 1:
                    ans = length
                elif max_f % 2 == 0:
                    half = max_f // 2
                    c1 = freq_cnt.get(half, 0)
                    c2 = freq_cnt.get(max_f, 0)
                    if c1 > 0 and c2 > 0 and c1 + c2 == distinct:
                        ans = length
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 2, 2, 1, 2, 3, 3, 3], 5),
        ([5, 5, 5, 5], 4),
        ([1, 2, 3, 4], 1),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = sol.getLength(nums)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
