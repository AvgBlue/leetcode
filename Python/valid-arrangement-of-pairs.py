from collections import Counter, defaultdict


class Solution:

    
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        len_pairs = len(pairs)
        graph={i:[] for i in range(len_pairs)}
        start_dict=defaultdict(list)
        for i,pair in enumerate(pairs):
            start_dict[pair[0]].append(i)
        for i,pair in enumerate(pairs):
            graph[i]=start_dict[pair[1]]
        print(graph)

        def topological_sort(grath:dict[int,list]):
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
        sorted_order=topological_sort(graph)
        return [pairs[i] for i in sorted_order]


def is_valid(pairs, actual):
    if not isinstance(actual, (list, tuple)) or len(actual) != len(pairs):
        return False
    if any(
        not isinstance(pair, (list, tuple)) or len(pair) != 2
        or any(type(item) is not int for item in pair)
        for pair in actual
    ):
        return False
    return Counter(map(tuple, pairs)) == Counter(map(tuple, actual)) and all(
        left[1] == right[0] for left, right in zip(actual, actual[1:])
    )


def run_tests():
    cases = [
        ([[5, 1], [4, 5], [11, 9], [9, 4]], [[11, 9], [9, 4], [4, 5], [5, 1]]),
        ([[1, 3], [3, 2], [2, 1]], [[1, 3], [3, 2], [2, 1]]),
        ([[1, 2], [1, 3], [2, 1]], [[1, 2], [2, 1], [1, 3]]),
        ([[0, 10**9]], [[0, 10**9]]),
        ([[10**9, 2], [0, 10**9]], [[0, 10**9], [10**9, 2]]),
    ]

    solution = Solution()
    passed = 0
    for index, (pairs, expected) in enumerate(cases, 1):
        actual = solution.validArrangement([pair[:] for pair in pairs])
        ok = is_valid(pairs, actual)
        passed += ok
        print(f"Case {index}: {'PASS' if ok else 'FAIL'}")
        print(f"  Input: {pairs}")
        print(f"  Expected (one valid result): {expected}")
        print(f"  Actual: {actual}")

    print(f"\n{passed}/{len(cases)} tests passed")


if __name__ == "__main__":
    run_tests()
