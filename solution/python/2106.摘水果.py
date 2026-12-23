"""2106. 摘水果"""


class Solution:
    def maxTotalFruits(self, fruits: list[list[int]], startPos: int, k: int) -> int:
        def steps(l_pos: int, r_pos: int) -> int:
            return (r_pos - l_pos) + min(abs(startPos - l_pos), abs(startPos - r_pos))

        left = 0
        cur = 0
        ans = 0
        for right, (r_pos, amt) in enumerate(fruits):
            cur += amt
            while left <= right and steps(fruits[left][0], r_pos) > k:
                cur -= fruits[left][1]
                left += 1
            if cur > ans:
                ans = cur
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[2, 8], [6, 3], [8, 6]], 5, 4, 9),
        ([[0, 9], [4, 1], [5, 7], [6, 2], [7, 4], [10, 9]], 5, 4, 14),
        ([[0, 3], [6, 4], [8, 5]], 3, 2, 0),
    ]
    for i, (fruits, start_pos, k, expected) in enumerate(test_cases):
        result = sol.maxTotalFruits(fruits, start_pos, k)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
