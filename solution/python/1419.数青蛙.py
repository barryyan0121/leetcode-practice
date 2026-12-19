"""1419. 数青蛙"""


class Solution:
    def minNumberOfFrogs(self, croakOfFrogs: str) -> int:
        order = {"c": 0, "r": 1, "o": 2, "a": 3, "k": 4}
        counts = [0] * 4
        active = 0
        max_frogs = 0

        for ch in croakOfFrogs:
            if ch not in order:
                return -1
            idx = order[ch]
            if idx == 0:
                counts[0] += 1
                active += 1
                if active > max_frogs:
                    max_frogs = active
            else:
                if counts[idx - 1] == 0:
                    return -1
                counts[idx - 1] -= 1
                if idx == 4:
                    active -= 1
                else:
                    counts[idx] += 1

        return max_frogs if active == 0 else -1


if __name__ == "__main__":
    test_cases = [
        ("croakcroak", 1),
        ("crcoakroak", 2),
        ("croakcrook", -1),
        ("croakcroa", -1),
    ]
    for _, (s, expected) in enumerate(test_cases):
        assert Solution().minNumberOfFrogs(s) == expected
