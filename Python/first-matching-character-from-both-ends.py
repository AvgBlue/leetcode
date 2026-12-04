class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        pass


def run_tests():
    sol = Solution()

    tests = [
        ("abcacbd", 1),
        ("abc", 1),
        ("abcdab", -1),
        ("a", 0),
        ("abba", 0),
        ("abbc", 1),
        ("ab", -1),
    ]

    passed = 0
    for i, (s, expected) in enumerate(tests, start=1):
        result = sol.firstMatchingIndex(s)
        print(f"Test {i}: s={s!r}, result={result!r}, expected={expected!r}")
        if result == expected:
            passed += 1
            print("Passed\n")
        else:
            print("FAILED\n")

    print(f"{passed}/{len(tests)} tests passed")


if __name__ == "__main__":
    run_tests()
