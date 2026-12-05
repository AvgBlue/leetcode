class Solution:
    def resultingString(self, s: str) -> str:
        pass


def run_tests():
    sol = Solution()

    tests = [
        ("abc", "c"),
        ("adcb", ""),
        ("zadb", "db"),
        ("q", "q"),
        ("az", ""),
        ("aacc", "aacc"),
        ("abca", "ca"),
    ]

    passed = 0
    for i, (s, expected) in enumerate(tests, start=1):
        result = sol.resultingString(s)
        print(f"Test {i}: s={s!r}, result={result!r}, expected={expected!r}")
        if result == expected:
            passed += 1
            print("Passed\n")
        else:
            print("FAILED\n")

    print(f"{passed}/{len(tests)} tests passed")


if __name__ == "__main__":
    run_tests()
