"""3692. 众数频率字符"""

from collections import Counter, defaultdict


class Solution:
    def majorityFrequencyGroup(self, s: str) -> str:
        cnt = Counter(s)
        groups: dict[int, list[str]] = defaultdict(list)
        for ch, freq in cnt.items():
            groups[freq].append(ch)

        best_freq = 0
        best_chars: list[str] = []
        for freq, chars in groups.items():
            if len(chars) > len(best_chars) or (
                len(chars) == len(best_chars) and freq > best_freq
            ):
                best_freq = freq
                best_chars = chars

        return "".join(best_chars)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("aaabbbccdddde", "ab"),
        ("abcd", "abcd"),
        ("pfpfgi", "fp"),
    ]
    for i, (s, expected) in enumerate(test_cases):
        result = sol.majorityFrequencyGroup(s)
        assert sorted(result) == sorted(
            expected
        ), f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
