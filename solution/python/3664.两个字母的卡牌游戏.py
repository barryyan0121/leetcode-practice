"""3664. 两个字母的卡牌游戏"""

from collections import Counter


class Solution:
    def score(self, cards: list[str], x: str) -> int:
        cnt_left: Counter[str] = Counter()
        cnt_right: Counter[str] = Counter()
        both = 0
        for c in cards:
            if c[0] == x and c[1] == x:
                both += 1
            elif c[0] == x:
                cnt_left[c[1]] += 1
            elif c[1] == x:
                cnt_right[c[0]] += 1

        def pair_info(cnt: Counter[str]) -> tuple[int, int]:
            total = sum(cnt.values())
            mx = max(cnt.values(), default=0)
            pairs = min(total // 2, total - mx)
            leftover = total - 2 * pairs
            return pairs, leftover

        p1, rem1 = pair_info(cnt_left)
        p2, rem2 = pair_info(cnt_right)

        # Match `both` cards with leftovers first
        base_pairs = p1 + p2
        rem = rem1 + rem2
        used_with_rem = min(both, rem)
        ans = base_pairs + used_with_rem
        both -= used_with_rem
        # Remaining `both` cards can split existing same-side pairs (each both splits 1 pair into 2 pairs)
        ans += min(both // 2, base_pairs)
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (["aa", "ab", "ba", "ac"], "a", 2),
        (["aa", "ab", "ba"], "a", 1),
        (["aa", "ab", "ba", "ac"], "b", 0),
    ]
    for idx, (cards, x, expected) in enumerate(test_cases):
        result = solution.score(cards, x)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
