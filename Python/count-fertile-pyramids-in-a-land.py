class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        pass


def run_tests():
    cases = [
        ([[0, 1, 1, 0], [1, 1, 1, 1]], 2),
        ([[1, 1, 1], [1, 1, 1]], 2),
        ([[1, 1, 1, 1, 0], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [0, 1, 0, 0, 1]], 13),
        ([[1]], 0),
        ([[1, 1, 1, 1, 1]], 0),
        ([[1, 1, 1], [0, 1, 0]], 1),
        ([[0, 0, 0], [0, 0, 0]], 0),
        ([[1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1]], 44),
    ]

    solution = Solution()
    passed = 0
    for i, (grid, expected) in enumerate(cases, 1):
        actual = solution.countPyramids([row.copy() for row in grid])
        ok = actual == expected
        passed += ok
        print(f"Test {i}: {'PASS' if ok else 'FAIL'}")
        print(f"  grid: {grid}")
        print(f"  Expected: {expected}")
        print(f"  Actual:   {actual}")

    print(f"\nPassed {passed}/{len(cases)} tests.")


if __name__ == "__main__":
    run_tests()
