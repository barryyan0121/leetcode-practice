"""3887. 增量偶权环查询"""


class Solution:
    def numberOfEdgesAdded(self, n: int, edges: list[list[int]]) -> int:
        parent = list(range(n))
        parity = [0] * n

        def find(x: int) -> tuple[int, int]:
            path = []
            while parent[x] != x:
                path.append(x)
                x = parent[x]
            root = x
            acc = 0
            for node in reversed(path):
                acc ^= parity[node]
                parity[node] = acc
                parent[node] = root
            return root, acc

        ans = 0
        for u, v, w in edges:
            ru, pu = find(u)
            rv, pv = find(v)
            if ru == rv:
                if (pu ^ pv) == w:
                    ans += 1
            else:
                parent[ru] = rv
                parity[ru] = pu ^ pv ^ w
                ans += 1
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (3, [[0, 1, 1], [1, 2, 1], [0, 2, 1]], 2),
        (3, [[0, 1, 1], [1, 2, 1], [0, 2, 0]], 3),
        (4, [[0, 1, 0], [1, 2, 1], [2, 3, 1], [0, 3, 0]], 4),
    ]
    for idx, (n, edges, expected) in enumerate(test_cases):
        result = sol.numberOfEdgesAdded(n, edges)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
