"""2105. 给植物浇水 II"""


class Solution:
    def minimumRefill(self, plants: list[int], capacityA: int, capacityB: int) -> int:
        left, right = 0, len(plants) - 1
        a, b = capacityA, capacityB
        refills = 0
        while left < right:
            if a < plants[left]:
                refills += 1
                a = capacityA
            a -= plants[left]
            left += 1

            if b < plants[right]:
                refills += 1
                b = capacityB
            b -= plants[right]
            right -= 1

        if left == right and max(a, b) < plants[left]:
            refills += 1
        return refills


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([2, 2, 3, 3], 5, 5, 1),
        ([2, 2, 3, 3], 3, 4, 2),
        ([5], 10, 8, 0),
    ]
    for i, (plants, cap_a, cap_b, expected) in enumerate(test_cases):
        result = sol.minimumRefill(plants, cap_a, cap_b)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
