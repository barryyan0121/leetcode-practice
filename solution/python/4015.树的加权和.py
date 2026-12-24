"""4015. 树的加权和"""

from collections import deque


class Solution:
    def weightedSum(self, parent: list[int], nums: list[int]) -> int:
        n = len(parent)
        children: list[list[int]] = [[] for _ in range(n)]
        for i in range(1, n):
            children[parent[i]].append(i)

        depth = [0] * n
        depth[0] = 1
        q: deque[int] = deque([0])
        h = 1
        while q:
            u = q.popleft()
            du = depth[u]
            if du > h:
                h = du
            for v in children[u]:
                depth[v] = du + 1
                q.append(v)

        return sum(nums[i] * (h - depth[i] + 1) for i in range(n))


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([-1, 0, 0, 0, 2, 2], [5, 2, 3, 1, 4, 6], 37),
        ([-1, 0, 1, 2], [1, 2, 3, 4], 20),
    ]
    for idx, (parent, nums, expected) in enumerate(test_cases):
        result = sol.weightedSum(parent, nums)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
