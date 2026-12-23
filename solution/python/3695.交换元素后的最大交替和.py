"""3695. 交换元素后的最大交替和"""

from collections import defaultdict


class Solution:
    def maxAlternatingSum(self, nums: list[int], swaps: list[list[int]]) -> int:
        n = len(nums)
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for u, v in swaps:
            ru, rv = find(u), find(v)
            if ru != rv:
                parent[ru] = rv

        comp_vals: dict[int, list[int]] = defaultdict(list)
        comp_even: dict[int, int] = defaultdict(int)
        for i, val in enumerate(nums):
            r = find(i)
            comp_vals[r].append(val)
            if i % 2 == 0:
                comp_even[r] += 1

        ans = 0
        for r, vals in comp_vals.items():
            vals.sort(reverse=True)
            e = comp_even[r]
            ans += sum(vals[:e]) - sum(vals[e:])
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 2, 3], [[0, 2], [1, 2]], 4),
        ([1, 2, 3], [[1, 2]], 2),
        ([1, 1000000000, 1, 1000000000, 1, 1000000000], [], -2999999997),
    ]
    for i, (nums, swaps, expected) in enumerate(test_cases):
        result = sol.maxAlternatingSum(nums, swaps)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
