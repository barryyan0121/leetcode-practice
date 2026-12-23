"""3615. 图中的最长回文路径"""


class Solution:
    def maxLen(self, n: int, edges: list[list[int]], label: str) -> int:
        g: list[list[int]] = [[] for _ in range(n)]
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)

        # Bitmask DP over endpoints (u, v) where u <= v
        dp = [[0] * n for _ in range(n)]
        states: list[tuple[int, int, int]] = []
        seen: set[int] = set()

        def encode(mask: int, u: int, v: int) -> int:
            if u > v:
                u, v = v, u
            return (mask << 8) | (u << 4) | v

        ans = 1
        # Length 1 centers
        for i in range(n):
            code = encode(1 << i, i, i)
            if code not in seen:
                seen.add(code)
                states.append((1 << i, i, i))

        # Length 2 centers
        for u, v in edges:
            if label[u] == label[v]:
                code = encode((1 << u) | (1 << v), u, v)
                if code not in seen:
                    seen.add(code)
                    states.append(((1 << u) | (1 << v), min(u, v), max(u, v)))
                    ans = max(ans, 2)

        idx = 0
        while idx < len(states):
            mask, u, v = states[idx]
            idx += 1
            cur_len = mask.bit_count()
            if cur_len > ans:
                ans = cur_len
            for nu in g[u]:
                if (mask >> nu) & 1:
                    continue
                cu = label[nu]
                for nv in g[v]:
                    if nv == nu or ((mask >> nv) & 1):
                        continue
                    if label[nv] == cu:
                        nmask = mask | (1 << nu) | (1 << nv)
                        a, b = (nu, nv) if nu < nv else (nv, nu)
                        code = (nmask << 8) | (a << 4) | b
                        if code not in seen:
                            seen.add(code)
                            states.append((nmask, a, b))
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (3, [[0, 1], [1, 2]], "aba", 3),
        (3, [[0, 1], [0, 2]], "abc", 1),
        (4, [[0, 2], [0, 3], [3, 1]], "bbac", 3),
    ]
    for idx, (n, edges, label, expected) in enumerate(test_cases):
        result = solution.maxLen(n, edges, label)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
