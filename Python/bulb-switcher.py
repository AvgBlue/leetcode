class Solution:
    def bulbSwitch(self, n: int) -> int:
        pass


def run_tests() -> None:
    cases = [
        (3, 1),
        (0, 0),
        (1, 1),
        (2, 1),
        (4, 2),
        (8, 2),
        (9, 3),
        (10, 3),
        (25, 5),
    ]
    solution = Solution()
    passed = 0

    for i, (n, expected) in enumerate(cases, 1):
        actual = solution.bulbSwitch(n)
        ok = actual == expected
        passed += ok
        print(f"Case {i}: {'PASS' if ok else 'FAIL'} | actual={actual!r}, expected={expected!r}")

    print(f"{passed}/{len(cases)} passed")


if __name__ == "__main__":
    run_tests()
