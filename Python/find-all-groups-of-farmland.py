class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        pass


def run_tests() -> None:
    cases = [
        ("Diagonal groups", [[1,0,0],[0,1,1],[0,1,1]], [[0,0,0,0],[1,1,2,2]]),
        ("One square", [[1,1],[1,1]], [[0,0,1,1]]),
        ("No farmland", [[0]], []),
        ("Single hectare", [[1]], [[0,0,0,0]]),
        ("One row", [[0,1,1,0,1]], [[0,1,0,2],[0,4,0,4]]),
        ("One column", [[1],[1],[0],[1]], [[0,0,1,0],[3,0,3,0]]),
        ("Rectangles at edges", [[0,1,1,1,0],[0,1,1,1,0],[0,0,0,0,1],[1,1,0,0,1]], [[0,1,1,3],[2,4,3,4],[3,0,3,1]]),
        ("Diagonal singletons", [[1,0,1],[0,1,0],[1,0,1]], [[0,0,0,0],[0,2,0,2],[1,1,1,1],[2,0,2,0],[2,2,2,2]]),
    ]

    passed = 0
    for name, land, expected in cases:
        actual = Solution().findFarmland([row[:] for row in land])
        ok = actual is not None and sorted(actual) == sorted(expected)
        passed += int(ok)
        print(f"{'PASS' if ok else 'FAIL'}: {name}")
        print(f"  Input:    {land}")
        print(f"  Actual:   {actual}")
        print(f"  Expected: {expected}")

    print(f"\n{passed}/{len(cases)} tests passed")


if __name__ == "__main__":
    run_tests()
