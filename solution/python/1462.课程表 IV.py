"""1462. 课程表 IV"""

from collections import deque


class Solution:
    def checkIfPrerequisite(
        self,
        numCourses: int,
        prerequisites: list[list[int]],
        queries: list[list[int]],
    ) -> list[bool]:
        graph: list[list[int]] = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses
        for u, v in prerequisites:
            graph[u].append(v)
            indegree[v] += 1

        ancestors = [0] * numCourses
        dq = deque(i for i in range(numCourses) if indegree[i] == 0)
        while dq:
            u = dq.popleft()
            for v in graph[u]:
                ancestors[v] |= ancestors[u] | (1 << u)
                indegree[v] -= 1
                if indegree[v] == 0:
                    dq.append(v)

        return [bool(ancestors[v] & (1 << u)) for u, v in queries]


if __name__ == "__main__":
    test_cases = [
        ((2, [[1, 0]], [[0, 1], [1, 0]]), [False, True]),
        ((2, [], [[1, 0], [0, 1]]), [False, False]),
        ((3, [[1, 2], [1, 0], [2, 0]], [[1, 0], [1, 2]]), [True, True]),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().checkIfPrerequisite(*args) == expected
