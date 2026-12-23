"""3680. 生成赛程"""


class Solution:
    def generateSchedule(self, n: int) -> list[list[int]]:
        if n <= 4:
            return []

        res: list[list[int]] = []
        used: set[tuple[int, int]] = set()
        total = n * (n - 1)

        # Standard volcik cyclic round-robin order:
        # iterate distance d from 2..n-2, then 1, n-1 with stride to avoid overlap
        def ok(a: int, b: int, p: int, q: int) -> bool:
            return a != p and a != q and b != p and b != q

        for d in list(range(2, n - 1)) + [1, n - 1]:
            if d == n - 1:
                continue
            for j in range(n):
                if not res:
                    a, b = j, (j + d) % n
                    res.append([a, b])
                    used.add((a, b))
                    a, b = (j + d) % n, j
                    # Skip immediate reverse
                    continue
                for a, b in ((j, (j + d) % n), ((j + d) % n, j)):
                    if (a, b) not in used and ok(a, b, res[-1][0], res[-1][1]):
                        res.append([a, b])
                        used.add((a, b))

        remaining = [
            (a, b) for a in range(n) for b in range(n) if a != b and (a, b) not in used
        ]
        # Greedily insert remaining matches into any valid gap
        changed = True
        while remaining and changed:
            changed = False
            nxt_rem = []
            for a, b in remaining:
                placed = False
                for pos in range(len(res) + 1):
                    left_ok = pos == 0 or ok(a, b, res[pos - 1][0], res[pos - 1][1])
                    right_ok = pos == len(res) or ok(a, b, res[pos][0], res[pos][1])
                    if left_ok and right_ok:
                        res.insert(pos, [a, b])
                        used.add((a, b))
                        placed = True
                        changed = True
                        break
                if not placed:
                    nxt_rem.append((a, b))
            remaining = nxt_rem

        return res if len(res) == total else []


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (2, False),
        (3, False),
        (4, False),
        (5, True),
        (6, True),
        (7, True),
        (8, True),
        (9, True),
        (10, True),
        (15, True),
        (20, True),
        (50, True),
    ]
    for i, (n, should_exist) in enumerate(test_cases):
        sched = sol.generateSchedule(n)
        if not should_exist:
            assert sched == [], f"Case {i} (n={n}): expected [], got {sched}"
        else:
            expected_len = n * (n - 1)
            assert (
                len(sched) == expected_len
            ), f"Case {i} (n={n}): expected len {expected_len}, got {len(sched)}"
            seen = set()
            for day, (h, a) in enumerate(sched):
                assert h != a and 0 <= h < n and 0 <= a < n
                assert (h, a) not in seen
                seen.add((h, a))
                if day > 0:
                    ph, pa = sched[day - 1]
                    assert h != ph and h != pa and a != ph and a != pa
    print(f"All {len(test_cases)} test cases passed!")
