"""2359. 找到离给定两个节点最近的节点"""


class Solution:
    def closestMeetingNode(self, edges: list[int], node1: int, node2: int) -> int:
        n = len(edges)

        def get_dists(start: int) -> list[int]:
            dist = [-1] * n
            d = 0
            cur = start
            while cur != -1 and dist[cur] == -1:
                dist[cur] = d
                cur = edges[cur]
                d += 1
            return dist

        d1 = get_dists(node1)
        d2 = get_dists(node2)
        best_dist = float("inf")
        best_node = -1
        for i in range(n):
            if d1[i] != -1 and d2[i] != -1:
                m = max(d1[i], d2[i])
                if m < best_dist:
                    best_dist = m
                    best_node = i
        return best_node


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([2, 2, 3, -1], 0, 1, 2),
        ([1, 2, -1], 0, 2, 2),
    ]
    for i, (edges, n1, n2, expected) in enumerate(test_cases):
        result = sol.closestMeetingNode(edges, n1, n2)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
