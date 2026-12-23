"""3885. 设计事件管理器"""

import heapq


class EventManager:
    def __init__(self, events: list[list[int]]) -> None:
        self.active: dict[int, int] = {}
        self.heap: list[tuple[int, int]] = []
        for event_id, priority in events:
            self.active[event_id] = priority
            heapq.heappush(self.heap, (-priority, event_id))

    def updatePriority(self, eventId: int, newPriority: int) -> None:
        self.active[eventId] = newPriority
        heapq.heappush(self.heap, (-newPriority, eventId))

    def pollHighest(self) -> int:
        while self.heap:
            neg_prio, event_id = heapq.heappop(self.heap)
            if self.active.get(event_id) == -neg_prio:
                del self.active[event_id]
                return event_id
        return -1


if __name__ == "__main__":
    test_cases = [
        (
            [[5, 7], [2, 7], [9, 4]],
            [
                ("pollHighest", (), 2),
                ("updatePriority", (9, 7), None),
                ("pollHighest", (), 5),
                ("pollHighest", (), 9),
            ],
        ),
        (
            [[4, 1], [7, 2]],
            [
                ("pollHighest", (), 7),
                ("pollHighest", (), 4),
                ("pollHighest", (), -1),
            ],
        ),
    ]
    for idx, (events, ops) in enumerate(test_cases):
        mgr = EventManager(events)
        for op_name, args, expected in ops:
            result = getattr(mgr, op_name)(*args)
            assert (
                result == expected
            ), f"Case {idx} op {op_name}{args} failed: got {result}, expected {expected}"
    print("All test cases passed!")
