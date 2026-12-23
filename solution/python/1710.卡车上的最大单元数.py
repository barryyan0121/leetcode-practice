"""1710. 卡车上的最大单元数"""


class Solution:
    def maximumUnits(self, boxTypes: list[list[int]], truckSize: int) -> int:
        boxTypes.sort(key=lambda x: x[1], reverse=True)
        ans = 0
        for boxes, units in boxTypes:
            take = min(boxes, truckSize)
            ans += take * units
            truckSize -= take
            if truckSize == 0:
                break
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[1, 3], [2, 2], [3, 1]], 4, 8),
        ([[5, 10], [2, 5], [4, 7], [3, 9]], 10, 91),
    ]
    for i, (box_types, truck_size, expected) in enumerate(test_cases):
        result = sol.maximumUnits([b[:] for b in box_types], truck_size)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
