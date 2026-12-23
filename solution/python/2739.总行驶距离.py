"""2739. 总行驶距离"""


class Solution:
    def distanceTraveled(self, mainTank: int, additionalTank: int) -> int:
        ans = 0
        while mainTank >= 5:
            mainTank -= 5
            ans += 50
            if additionalTank > 0:
                additionalTank -= 1
                mainTank += 1
        return ans + mainTank * 10


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (5, 10, 60),
        (1, 2, 10),
    ]
    for idx, (mainTank, additionalTank, expected) in enumerate(test_cases):
        result = solution.distanceTraveled(mainTank, additionalTank)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
