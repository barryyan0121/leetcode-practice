"""1600. 王位继承顺序"""

from collections import defaultdict


class ThroneInheritance:
    def __init__(self, kingName: str):
        self.king = kingName
        self.children: dict[str, list[str]] = defaultdict(list)
        self.dead: set[str] = set()

    def birth(self, parentName: str, childName: str) -> None:
        self.children[parentName].append(childName)

    def death(self, name: str) -> None:
        self.dead.add(name)

    def getInheritanceOrder(self) -> list[str]:
        order: list[str] = []

        def dfs(person: str) -> None:
            if person not in self.dead:
                order.append(person)
            for child in self.children[person]:
                dfs(child)

        dfs(self.king)
        return order


if __name__ == "__main__":
    t = ThroneInheritance("king")
    t.birth("king", "andy")
    t.birth("king", "bob")
    t.birth("king", "catherine")
    t.birth("andy", "matthew")
    t.birth("bob", "alex")
    t.birth("bob", "asha")
    order1 = t.getInheritanceOrder()
    t.death("bob")
    order2 = t.getInheritanceOrder()
    test_cases = [
        (order1, ["king", "andy", "matthew", "bob", "alex", "asha", "catherine"]),
        (order2, ["king", "andy", "matthew", "alex", "asha", "catherine"]),
    ]
    for _, (actual, expected) in enumerate(test_cases):
        assert actual == expected
