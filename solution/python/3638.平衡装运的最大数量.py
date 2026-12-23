"""3638. 平衡装运的最大数量"""


class Solution:
    def maxBalancedShipments(self, weight: list[int]) -> int:
        ans = 0
        mx = 0
        for x in weight:
            if x > mx:
                mx = x
            elif x < mx:
                ans += 1
                mx = 0
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([2, 5, 1, 4, 3], 2),
        ([4, 4], 0),
    ]
    for idx, (weight, expected) in enumerate(test_cases):
        result = solution.maxBalancedShipments(weight)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
