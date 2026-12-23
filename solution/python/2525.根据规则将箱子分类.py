"""2525. 根据规则将箱子分类"""


class Solution:
    def categorizeBox(self, length: int, width: int, height: int, mass: int) -> str:
        bulky = (
            max(length, width, height) >= 10**4
            or length * width * height >= 10**9
        )
        heavy = mass >= 100
        if bulky and heavy:
            return "Both"
        if bulky:
            return "Bulky"
        if heavy:
            return "Heavy"
        return "Neither"


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (1000, 35, 700, 300, "Heavy"),
        (200, 50, 800, 50, "Neither"),
    ]
    for i, (l, w, h, m, expected) in enumerate(test_cases):
        result = sol.categorizeBox(l, w, h, m)
        assert result == expected, f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
