"""1775. 通过最少操作次数使数组的和相等"""


class Solution:
    def minOperations(self, nums1: list[int], nums2: list[int]) -> int:
        s1, s2 = sum(nums1), sum(nums2)
        if s1 == s2:
            return 0
        if s1 > s2:
            nums1, nums2 = nums2, nums1
            s1, s2 = s2, s1
        diff = s2 - s1
        cnt = [0] * 6
        for x in nums1:
            cnt[6 - x] += 1
        for x in nums2:
            cnt[x - 1] += 1
        ops = 0
        for gain in range(5, 0, -1):
            if cnt[gain] == 0:
                continue
            need = (diff + gain - 1) // gain
            take = min(need, cnt[gain])
            ops += take
            diff -= take * gain
            if diff <= 0:
                return ops
        return -1


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 2, 3, 4, 5, 6], [1, 1, 2, 2, 2, 2], 3),
        ([1, 1, 1, 1, 1, 1, 1], [6], -1),
        ([6, 6], [1], 3),
    ]
    for i, (nums1, nums2, expected) in enumerate(test_cases):
        result = sol.minOperations(nums1, nums2)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
