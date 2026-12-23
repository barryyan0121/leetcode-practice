"""3899. 三角形的内角度数"""

import math


class Solution:
    def internalAngles(self, sides: list[int]) -> list[float]:
        a, b, c = sorted(sides)
        if a + b <= c:
            return []

        def angle(x: int, y: int, z: int) -> float:
            cos_val = (x * x + y * y - z * z) / (2 * x * y)
            cos_val = max(-1.0, min(1.0, cos_val))
            return math.degrees(math.acos(cos_val))

        return sorted([angle(b, c, a), angle(a, c, b), angle(a, b, c)])


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([3, 4, 5], [36.86989764584402, 53.13010235415598, 90.0]),
        ([2, 4, 2], []),
        ([5, 5, 5], [60.0, 60.0, 60.0]),
    ]
    for idx, (sides, expected) in enumerate(test_cases):
        result = sol.internalAngles(sides)
        assert len(result) == len(expected), f"Case {idx} length mismatch"
        for r, e in zip(result, expected):
            assert (
                abs(r - e) < 1e-5
            ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
