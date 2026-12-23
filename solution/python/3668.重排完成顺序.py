"""3668. 重排完成顺序"""


class Solution:
    def recoverOrder(self, order: list[int], friends: list[int]) -> list[int]:
        friend_set = set(friends)
        return [x for x in order if x in friend_set]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([3, 1, 2, 5, 4], [1, 3, 4], [3, 1, 4]),
        ([1, 4, 5, 3, 2], [2, 5], [5, 2]),
    ]
    for i, (order, friends, expected) in enumerate(test_cases):
        result = sol.recoverOrder(order, friends)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
