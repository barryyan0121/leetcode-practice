"""1769. 移动所有球到每个盒子所需的最小操作数"""


class Solution:
    def minOperations(self, boxes: str) -> list[int]:
        n = len(boxes)
        ans = [0] * n
        balls = 0
        ops = 0
        for i in range(n):
            ans[i] += ops
            if boxes[i] == "1":
                balls += 1
            ops += balls

        balls = 0
        ops = 0
        for i in range(n - 1, -1, -1):
            ans[i] += ops
            if boxes[i] == "1":
                balls += 1
            ops += balls
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("110", [1, 1, 3]),
        ("001011", [11, 8, 5, 4, 3, 4]),
    ]
    for i, (boxes, expected) in enumerate(test_cases):
        result = sol.minOperations(boxes)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
