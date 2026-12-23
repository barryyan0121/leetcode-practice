"""3886. 可排序整数求和"""

from math import isqrt


class Solution:
    def sortableIntegers(self, nums: list[int]) -> int:
        n = len(nums)

        def is_sortable(k: int) -> bool:
            prev_max = -(10**18)
            for start in range(0, n, k):
                end = start + k
                desc = 0
                mn = mx = nums[start]
                for i in range(start, end):
                    cur = nums[i]
                    if cur < mn:
                        mn = cur
                    if cur > mx:
                        mx = cur
                    nxt = nums[i + 1] if i + 1 < end else nums[start]
                    if cur > nxt:
                        desc += 1
                        if desc > 1:
                            return False
                if prev_max > mn:
                    return False
                prev_max = mx
            return True

        ans = 0
        for d in range(1, isqrt(n) + 1):
            if n % d == 0:
                if is_sortable(d):
                    ans += d
                other = n // d
                if other != d and is_sortable(other):
                    ans += other
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([3, 1, 2], 3),
        ([7, 6, 5], 0),
        ([5, 8], 3),
        ([3, 1, 2, 6, 4, 5], 3),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = sol.sortableIntegers(nums)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
