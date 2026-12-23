"""3618. 根据质数下标分割数组"""


class Solution:
    def splitArray(self, nums: list[int]) -> int:
        n = len(nums)
        is_prime = [True] * n
        if n > 0:
            is_prime[0] = False
        if n > 1:
            is_prime[1] = False
        for i in range(2, int(n**0.5) + 1):
            if is_prime[i]:
                for j in range(i * i, n, i):
                    is_prime[j] = False
        diff = sum(x if is_prime[i] else -x for i, x in enumerate(nums))
        return abs(diff)


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([2, 3, 4], 1),
        ([-1, 5, 7, 0], 3),
        ([10, 20, 30, 40, 50, 60], 50),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = solution.splitArray(nums)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
