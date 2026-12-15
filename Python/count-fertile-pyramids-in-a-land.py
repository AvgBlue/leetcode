class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        row_count = len(grid)
        column_count = len(grid[0])
        result = 0

        def get_row_radius(row):
            radius = row[:]

            for i in range(1, column_count):
                if row[i]:
                    radius[i] = radius[i-1] + 1

            running = 0

            for i in range(column_count-1, -1, -1):
                if row[i]:
                    running += 1
                    if running < radius[i]:
                        radius[i] = running
                else:
                    running = 0

            return radius
        zero_list=[[0] * column_count]
        radius_grid = zero_list+ [get_row_radius(row) for row in grid]+ zero_list

        for direction in (1, -1):
            pyramid_height = [1] * column_count

            for i in range(1, row_count+1)[::direction]:
                for j in range(1, column_count-1):
                    if radius_grid[i][j]:
                        radius = pyramid_height[j]
                        row = i + direction * radius

                        while radius_grid[row][j] > radius:
                            radius += 1
                            row += direction

                        result += radius - 1

                        if radius > 1:
                            pyramid_height[j] = radius - 1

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
