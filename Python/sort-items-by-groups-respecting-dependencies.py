class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        next_group = m

        for i in range(n):
            if group[i] == -1:
                group[i] = next_group
                next_group += 1
        m=next_group 
        in_group_graph=[{} for _ in range(m)]
        group_grath={i:set() for i in range(m)}
        for i,group_index in zip(range(n),group):
            in_group_graph[group_index][i]=[]
        for item, li in enumerate(beforeItems):
            for element in li:
                if group[item] == group[element]:
                    in_group_graph[group[item]][item].append(element)
                else:
                    group_grath[group[item]].add(group[element])
            def topological_sort(graph:dict[int,list]):
                visited=set()
                entry=[]
                exit=[]
                time=0
                def dfs(u):
                    if u in visited:
                        return 
                    visited.add(u)
                    entry.append(u)
                    for v in graph[u]:
                        dfs(v)

                    exit.append(u)
                for u in graph.keys():
                    dfs(u)
                return exit[::-1]
     
        return []
        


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
        # (8, 2, [-1, -1, 1, 0, 0, 1, 0, -1], [[], [6], [5], [6], [3], [], [4], []], []),
        # (1, 1, [-1], [[]], [0]),
        # (4, 2, [0, 1, 0, 1], [[], [], [], []], [0, 2, 1, 3]),
        # (4, 2, [0, 1, 0, 1], [[], [0], [1], []], []),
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
