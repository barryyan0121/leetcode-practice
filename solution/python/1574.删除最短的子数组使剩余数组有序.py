"""1574. 删除最短的子数组使剩余数组有序"""


class Solution:
    def findLengthOfShortestSubarray(self, arr: list[int]) -> int:
        n = len(arr)
        right = n - 1
        while right > 0 and arr[right - 1] <= arr[right]:
            right -= 1
        if right == 0:
            return 0

        ans = right
        left = 0
        while left < n and (left == 0 or arr[left - 1] <= arr[left]):
            while right < n and arr[right] < arr[left]:
                right += 1
            ans = min(ans, right - left - 1)
            left += 1
        return ans


if __name__ == "__main__":
    test_cases = [
        ([1, 2, 3, 10, 4, 2, 3, 5], 3),
        ([5, 4, 3, 2, 1], 4),
        ([1, 2, 3], 0),
        ([1], 0),
    ]
    for _, (arr, expected) in enumerate(test_cases):
        assert Solution().findLengthOfShortestSubarray(arr) == expected
