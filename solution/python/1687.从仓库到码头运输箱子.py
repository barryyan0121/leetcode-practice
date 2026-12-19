"""1687. 从仓库到码头运输箱子"""

from collections import deque


class Solution:
    def boxDelivering(
        self,
        boxes: list[list[int]],
        portsCount: int,
        maxBoxes: int,
        maxWeight: int,
    ) -> int:
        n = len(boxes)
        p = [0] * (n + 1)
        w = [0] * (n + 1)
        neg = [0] * (n + 1)
        prefix_w = [0] * (n + 1)

        for i in range(1, n + 1):
            p[i], w[i] = boxes[i - 1]
            if i > 1:
                neg[i] = neg[i - 1] + (1 if p[i] != p[i - 1] else 0)
            prefix_w[i] = prefix_w[i - 1] + w[i]

        dp = [0] * (n + 1)
        g = [0] * (n + 1)
        opt = deque([0])

        for i in range(1, n + 1):
            while i - opt[0] > maxBoxes or prefix_w[i] - prefix_w[opt[0]] > maxWeight:
                opt.popleft()
            dp[i] = g[opt[0]] + neg[i] + 2
            if i < n:
                g[i] = dp[i] - neg[i + 1]
                while opt and g[i] <= g[opt[-1]]:
                    opt.pop()
                opt.append(i)

        return dp[n]


if __name__ == "__main__":
    test_cases = [
        (([[1, 1], [2, 1], [1, 1]], 2, 3, 3), 4),
        (([[1, 2], [3, 3], [3, 1], [3, 1], [2, 4]], 3, 3, 6), 6),
        (([[1, 4], [1, 2], [2, 1], [2, 1], [3, 2], [3, 4]], 3, 6, 7), 6),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().boxDelivering(*args) == expected
