"""2028. 找出缺失的观测数据"""


class Solution:
    def missingRolls(self, rolls: list[int], mean: int, n: int) -> list[int]:
        rem = mean * (len(rolls) + n) - sum(rolls)
        if rem < n or rem > 6 * n:
            return []
        q, r = divmod(rem, n)
        return [q + 1] * r + [q] * (n - r)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([3, 2, 4, 3], 4, 2, True),
        ([1, 5, 6], 3, 4, True),
        ([1, 2, 3, 4], 6, 4, False),
    ]
    for i, (rolls, mean, n, valid) in enumerate(test_cases):
        result = sol.missingRolls(rolls, mean, n)
        if not valid:
            assert result == [], f"Test case {i} failed: expected [], got {result}"
        else:
            assert len(result) == n and all(1 <= x <= 6 for x in result)
            assert sum(rolls) + sum(result) == mean * (len(rolls) + n)
    print("All test cases passed!")
