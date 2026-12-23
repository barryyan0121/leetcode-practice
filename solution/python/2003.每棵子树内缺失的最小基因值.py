"""2003. 每棵子树内缺失的最小基因值"""


class Solution:
    def smallestMissingValueSubtree(
        self, parents: list[int], nums: list[int]
    ) -> list[int]:
        n = len(parents)
        ans = [1] * n
        if 1 not in nums:
            return ans

        children: list[list[int]] = [[] for _ in range(n)]
        for i in range(1, n):
            children[parents[i]].append(i)

        visited = [False] * n
        seen: set[int] = set()
        node = nums.index(1)
        mex = 1

        while node != -1:
            stack = [node]
            visited[node] = True
            while stack:
                u = stack.pop()
                seen.add(nums[u])
                for v in children[u]:
                    if not visited[v]:
                        visited[v] = True
                        stack.append(v)
            while mex in seen:
                mex += 1
            ans[node] = mex
            node = parents[node]
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([-1, 0, 0, 2], [1, 2, 3, 4], [5, 1, 1, 1]),
        ([-1, 0, 1, 0, 3, 3], [5, 4, 6, 2, 1, 3], [7, 1, 1, 4, 2, 1]),
        ([-1, 2, 3, 0, 2, 4, 1], [2, 3, 4, 5, 6, 7, 8], [1, 1, 1, 1, 1, 1, 1]),
    ]
    for i, (parents, nums, expected) in enumerate(test_cases):
        result = sol.smallestMissingValueSubtree(parents, nums)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
