"""3739. 统计主要元素子数组数目II"""


class Solution:
    def countMajoritySubarrays(self, nums: list[int], target: int) -> int:
        n = len(nums)
        size = 2 * n + 1
        bit = [0] * (size + 1)

        def add(idx: int, delta: int) -> None:
            while idx <= size:
                bit[idx] += delta
                idx += idx & -idx

        def query(idx: int) -> int:
            res = 0
            while idx > 0:
                res += bit[idx]
                idx -= idx & -idx
            return res

        s = n + 1
        add(s, 1)
        ans = 0
        for x in nums:
            s += 1 if x == target else -1
            ans += query(s - 1)
            add(s, 1)
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 2, 2, 3], 2, 5),
        ([1, 1, 1, 1], 1, 10),
        ([1, 2, 3], 4, 0),
    ]
    for i, (nums, target, expected) in enumerate(test_cases):
        result = sol.countMajoritySubarrays(nums, target)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
