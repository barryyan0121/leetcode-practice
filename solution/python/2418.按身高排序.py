"""2418. 按身高排序"""


class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        return [name for _, name in sorted(zip(heights, names), reverse=True)]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (["Mary", "John", "Emma"], [180, 165, 170], ["Mary", "Emma", "John"]),
        (["Alice", "Bob", "Bob"], [155, 185, 150], ["Bob", "Alice", "Bob"]),
    ]
    for i, (names, heights, expected) in enumerate(test_cases):
        result = sol.sortPeople(names, heights)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
