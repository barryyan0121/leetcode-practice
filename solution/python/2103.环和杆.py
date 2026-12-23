"""2103. 环和杆"""


class Solution:
    def countPoints(self, rings: str) -> int:
        masks = [0] * 10
        color_bit = {"R": 1, "G": 2, "B": 4}
        for i in range(0, len(rings), 2):
            masks[int(rings[i + 1])] |= color_bit[rings[i]]
        return sum(m == 7 for m in masks)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("B0B6G0R6R0R6G9", 1),
        ("B0R0G0R9R0B0G0", 1),
        ("G4", 0),
    ]
    for i, (rings, expected) in enumerate(test_cases):
        result = sol.countPoints(rings)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
