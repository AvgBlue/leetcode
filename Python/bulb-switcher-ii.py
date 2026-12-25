class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        pass


def run_tests() -> None:
    cases = [
        (1, 1, 2),
        (2, 1, 3),
        (3, 1, 4),
        (3, 0, 1),
        (1, 3, 2),
        (2, 2, 4),
        (3, 2, 7),
        (4, 3, 8),
        (6, 4, 8),
        (1000, 2, 7),
    ]
    solution = Solution()
    passed = 0

    for i, (n, presses, expected) in enumerate(cases, 1):
        actual = solution.flipLights(n, presses)
        ok = actual == expected
        passed += ok
        print(f"Case {i}: {'PASS' if ok else 'FAIL'} | actual={actual!r}, expected={expected!r}")

    print(f"{passed}/{len(cases)} passed")


if __name__ == "__main__":
    run_tests()
