"""2469. 温度转换"""


class Solution:
    def convertTemperature(self, celsius: float) -> list[float]:
        return [celsius + 273.15, celsius * 1.80 + 32.00]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (36.50, [309.65, 97.70]),
        (122.11, [395.26, 251.798]),
    ]
    for i, (c, expected) in enumerate(test_cases):
        result = sol.convertTemperature(c)
        assert all(
            abs(a - b) < 1e-5 for a, b in zip(result, expected)
        ), f"Test case {i} failed"
    print("All test cases passed!")
