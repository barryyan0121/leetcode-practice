"""1803. 统计异或值在范围内的数对有多少"""


class Solution:
    def countPairs(self, nums: list[int], low: int, high: int) -> int:
        max_bit = 14

        def count_le(limit: int) -> int:
            if limit < 0:
                return 0
            # Trie nodes stored as [child0, child1, count]
            nodes: list[list[int]] = [[-1, -1, 0]]
            ans = 0
            for x in nums:
                # Query count of inserted y with (x ^ y) <= limit
                cur = 0
                for b in range(max_bit, -1, -1):
                    if cur == -1:
                        break
                    xb = (x >> b) & 1
                    lb = (limit >> b) & 1
                    if lb == 1:
                        same = nodes[cur][xb]
                        if same != -1:
                            ans += nodes[same][2]
                        cur = nodes[cur][xb ^ 1]
                    else:
                        cur = nodes[cur][xb]
                if cur != -1:
                    ans += nodes[cur][2]

                # Insert x
                cur = 0
                for b in range(max_bit, -1, -1):
                    xb = (x >> b) & 1
                    nxt = nodes[cur][xb]
                    if nxt == -1:
                        nxt = len(nodes)
                        nodes[cur][xb] = nxt
                        nodes.append([-1, -1, 0])
                    cur = nxt
                    nodes[cur][2] += 1
            return ans

        return count_le(high) - count_le(low - 1)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 4, 2, 7], 2, 6, 6),
        ([9, 8, 4, 2, 1], 5, 14, 8),
    ]
    for i, (nums, low, high, expected) in enumerate(test_cases):
        result = sol.countPairs(nums, low, high)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
