from collections import deque

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        len_s = len(s)

        parent = list(range(len_s))
        rank = [0] * len_s

        def find(i):
            if parent[i] != i:
                parent[i] = find(parent[i])
            return parent[i]

        def union(i, j):
            root_i = find(i)
            root_j = find(j)

            if root_i == root_j:
                return

            if rank[root_i] < rank[root_j]:
                parent[root_i] = root_j
            elif rank[root_i] > rank[root_j]:
                parent[root_j] = root_i
            else:
                parent[root_j] = root_i
                rank[root_i] += 1

        for i, j in pairs:
            union(i, j)

        word_stacks = {}

        for i, c in enumerate(s):
            component = find(i)

            if component not in word_stacks:
                word_stacks[component] = deque()

            word_stacks[component].append(c)

        for component, stack in word_stacks.items():
            word_stacks[component] = deque(sorted(stack))

        result_list = [''] * len_s

        for i in range(len_s):
            component = find(i)
            result_list[i] = word_stacks[component].popleft()

        return "".join(result_list)
    

def run_tests():
    sol = Solution()

    tests = [
        (
            "dcab",
            [[0, 3], [1, 2]],
            "bacd",
        ),
        (
            "dcab",
            [[0, 3], [1, 2], [0, 2]],
            "abcd",
        ),
        (
            "cba",
            [[0, 1], [1, 2]],
            "abc",
        ),
        (
            "abc",
            [],
            "abc",
        ),
        (
            "z",
            [],
            "z",
        ),
        (
            "dcba",
            [[0, 1], [2, 3]],
            "cdab",
        ),
    ]

    failed = 0

    for i, (s, pairs, expected) in enumerate(tests, start=1):
        result = sol.smallestStringWithSwaps(
            s,
            [pair[:] for pair in pairs]
        )

        print(
            f"Test {i}: s={s!r}, pairs={pairs}, "
            f"result={result!r}, expected={expected!r}"
        )

        if result == expected:
            print("Passed\n")
        else:
            print("FAILED\n")
            failed += 1

    print(f"{len(tests) - failed}/{len(tests)} tests passed")


if __name__ == "__main__":
    run_tests()