"""2303. 计算应缴税款总额"""


class Solution:
    def calculateTax(self, brackets: list[list[int]], income: int) -> float:
        tax = 0.0
        prev = 0
        for upper, percent in brackets:
            if income <= prev:
                break
            taxable = min(income, upper) - prev
            tax += taxable * percent / 100.0
            prev = upper
        return tax


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[3, 50], [7, 10], [12, 25]], 10, 2.65),
        ([[1, 0], [4, 25], [5, 50]], 2, 0.25),
        ([[2, 50]], 0, 0.0),
    ]
    for i, (brackets, income, expected) in enumerate(test_cases):
        result = sol.calculateTax(brackets, income)
        assert (
            abs(result - expected) < 1e-5
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
