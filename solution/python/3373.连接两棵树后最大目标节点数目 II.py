"""3373. 连接两棵树后最大目标节点数目 II"""

from collections import deque


class Solution:
    def maxTargetNodes(
        self, edges1: list[list[int]], edges2: list[list[int]]
    ) -> list[int]:
        def color_tree(edges: list[list[int]]) -> tuple[list[int], list[int]]:
            n = len(edges) + 1
            g: list[list[int]] = [[] for _ in range(n)]
            for u, v in edges:
                g[u].append(v)
                g[v].append(u)
            color = [-1] * n
            color[0] = 0
            q = deque([0])
            cnt = [1, 0]
            while q:
                u = q.popleft()
                for v in g[u]:
                    if color[v] == -1:
                        color[v] = color[u] ^ 1
                        cnt[color[v]] += 1
                        q.append(v)
            return color, cnt

        color1, cnt1 = color_tree(edges1)
        _, cnt2 = color_tree(edges2)
        best2 = max(cnt2)
        return [cnt1[c] + best2 for c in color1]


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (
            [[0, 1], [0, 2], [2, 3], [2, 4]],
            [[0, 1], [0, 2], [0, 3], [2, 7], [1, 4], [4, 5], [4, 6]],
            [8, 7, 7, 8, 8],
        ),
        (
            [[0, 1], [0, 2], [0, 3], [0, 4]],
            [[0, 1], [1, 2], [2, 3]],
            [3, 6, 6, 6, 6],
        ),
    ]
    for idx, (edges1, edges2, expected) in enumerate(test_cases):
        result = solution.maxTargetNodes(edges1, edges2)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
