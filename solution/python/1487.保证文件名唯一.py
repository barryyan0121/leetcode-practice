"""1487. 保证文件名唯一"""


class Solution:
    def getFolderNames(self, names: list[str]) -> list[str]:
        next_k: dict[str, int] = {}
        result: list[str] = []
        for name in names:
            if name not in next_k:
                result.append(name)
                next_k[name] = 1
            else:
                k = next_k[name]
                candidate = f"{name}({k})"
                while candidate in next_k:
                    k += 1
                    candidate = f"{name}({k})"
                next_k[name] = k + 1
                next_k[candidate] = 1
                result.append(candidate)
        return result


if __name__ == "__main__":
    test_cases = [
        (["pes", "fifa", "gta", "pes(2019)"], ["pes", "fifa", "gta", "pes(2019)"]),
        (["gta", "gta(1)", "gta", "avalon"], ["gta", "gta(1)", "gta(2)", "avalon"]),
        (
            ["onepiece", "onepiece(1)", "onepiece(2)", "onepiece(3)", "onepiece"],
            ["onepiece", "onepiece(1)", "onepiece(2)", "onepiece(3)", "onepiece(4)"],
        ),
    ]
    for _, (names, expected) in enumerate(test_cases):
        assert Solution().getFolderNames(names) == expected
