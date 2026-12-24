"""3995. 转换字符串的最小成本 III"""


class Solution:
    def minCost(
        self, source: str, target: str, rules: list[list[str]], costs: list[int]
    ) -> int:
        n = len(source)
        # Group by (length, replacement) -> dict[pattern, min_effective_cost]
        by_len: dict[int, dict[str, dict[str, int]]] = {}
        for (pat, rep), c in zip(rules, costs):
            l = len(pat)
            eff = c + pat.count("*")
            rep_map = by_len.setdefault(l, {}).setdefault(rep, {})
            if pat not in rep_map or eff < rep_map[pat]:
                rep_map[pat] = eff

        # Convert to list of (pat_checks, eff_cost) per (l, rep)
        compiled: dict[int, dict[str, list[tuple[list[tuple[int, str]], int]]]] = {}
        for l, rep_dict in by_len.items():
            c_rep: dict[str, list[tuple[list[tuple[int, str]], int]]] = {}
            for rep, pat_map in rep_dict.items():
                items = []
                for pat, eff in pat_map.items():
                    checks = [(idx, ch) for idx, ch in enumerate(pat) if ch != "*"]
                    items.append((checks, eff))
                c_rep[rep] = items
            compiled[l] = c_rep

        inf = 10**18
        dp = [inf] * (n + 1)
        dp[0] = 0
        lengths = list(compiled.keys())

        for i in range(n):
            cur = dp[i]
            if cur == inf:
                continue
            if source[i] == target[i] and cur < dp[i + 1]:
                dp[i + 1] = cur
            for l in lengths:
                if i + l > n:
                    continue
                rep_items = compiled[l].get(target[i : i + l])
                if not rep_items:
                    continue
                for checks, eff in rep_items:
                    if cur + eff >= dp[i + l]:
                        continue
                    if all(source[i + idx] == ch for idx, ch in checks):
                        dp[i + l] = cur + eff

        return -1 if dp[n] == inf else dp[n]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("hello", "world", [["he", "wo"], ["llo", "rld"]], [3, 4], 7),
        ("cat", "dog", [["c*t", "dog"]], [2], 3),
        ("test", "next", [["*e*t", "next"]], [4], 6),
        ("abc", "xyz", [["a", "x"]], [1], -1),
    ]
    for idx, (source, target, rules, costs, expected) in enumerate(test_cases):
        result = sol.minCost(source, target, rules, costs)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
