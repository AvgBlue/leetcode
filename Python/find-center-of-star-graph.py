class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        e1=edges[0]
        e2=edges[1]
        if e1[0] in e2:
            return e1[0]
        return e1[1]


def run_tests():
    cases = [
        ([[1, 2], [2, 3], [4, 2]], 2),
        ([[1, 2], [5, 1], [1, 3], [1, 4]], 1),
        ([[2, 1], [3, 1]], 1),
        ([[1, 3], [3, 2]], 3),
        ([[1, 2], [3, 2]], 2),
        ([[6, 5], [4, 5], [5, 1], [3, 5], [5, 2]], 5),
        ([[7, 1], [2, 7], [7, 3], [4, 7], [5, 7], [7, 6]], 7),
        ([[3, 6], [1, 3], [2, 3], [3, 4], [5, 3]], 3),
        ([[4, 1], [4, 2], [4, 3], [5, 4], [4, 6], [7, 4], [4, 8]], 4),
        ([[2, 4], [3, 4], [1, 4]], 4),
    ]
    passed = 0
    for i, (edges, expected) in enumerate(cases, 1):
        actual = Solution().findCenter(edges)
        success = actual == expected
        passed += success
        print(f"Test {i}: {'PASS' if success else 'FAIL'} | actual={actual!r} | expected={expected!r}")
    print(f"Passed {passed}/{len(cases)} tests")


if __name__ == "__main__":
    run_tests()
