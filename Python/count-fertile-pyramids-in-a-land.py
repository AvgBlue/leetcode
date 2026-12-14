class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        row_count = len(grid)
        column_count = len(grid[0])
        result = 0

        def get_row_radius(row: list[int]) -> list[int]:
            left = row[:]
            right = row[:]

            for i in range(1, column_count):
                if left[i]:
                    left[i] = left[i-1] + 1

            for i in range(column_count-2, -1, -1):
                if right[i]:
                    right[i] = right[i+1] + 1

            return [min(left[i], right[i]) for i in range(column_count)]

        radius_grid = [get_row_radius(row) for row in grid]

        for direction in (1, -1):
            pyramid_height = [row[:] for row in grid]

            for i in range(row_count)[::direction]:
                for j in range(1, column_count-1):
                    if grid[i][j] == 1:
                        radius = pyramid_height[i][j]
                        while (0 <= (row := i + direction * radius) < row_count and radius_grid[row][j] > radius):
                            radius += 1

                        pyramid_height[i][j] = radius

                        if radius > 1:
                            pyramid_height[i+direction][j] = radius-1

            for i in range(row_count):
                for j in range(1, column_count-1):
                    height = pyramid_height[i][j]
                    result += height-1 if height > 1 else 0

        return result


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
