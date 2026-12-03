class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        pass


def matches_expected(result, n, group, before_items, expected):
    if not expected:
        return result == []
    if not isinstance(result, list) or sorted(result) != list(range(n)):
        return False

    position = {item: i for i, item in enumerate(result)}
    for item, prerequisites in enumerate(before_items):
        if any(position[other] >= position[item] for other in prerequisites):
            return False

    group_positions = {}
    for i, item in enumerate(result):
        if group[item] != -1:
            group_positions.setdefault(group[item], []).append(i)

    return all(indices[-1] - indices[0] + 1 == len(indices)
               for indices in group_positions.values())


def run_tests():
    sol = Solution()

    tests = [
        (8, 2, [-1, -1, 1, 0, 0, 1, 0, -1], [[], [6], [5], [6], [3, 6], [], [], []], [6, 3, 4, 1, 5, 2, 0, 7]),
        (8, 2, [-1, -1, 1, 0, 0, 1, 0, -1], [[], [6], [5], [6], [3], [], [4], []], []),
        (1, 1, [-1], [[]], [0]),
        (4, 2, [0, 1, 0, 1], [[], [], [], []], [0, 2, 1, 3]),
        (4, 2, [0, 1, 0, 1], [[], [0], [1], []], []),
    ]

    passed = 0
    for i, (n, m, group, before_items, expected) in enumerate(tests, start=1):
        result = sol.sortItems(n, m, group[:], [items[:] for items in before_items])
        print(f"Test {i}: result={result!r}, expected example={expected!r}")
        if matches_expected(result, n, group, before_items, expected):
            passed += 1
            print("Passed\n")
        else:
            print("FAILED\n")

    print(f"{passed}/{len(tests)} tests passed")


if __name__ == "__main__":
    run_tests()
