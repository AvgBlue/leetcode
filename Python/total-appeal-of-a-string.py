class Solution:
    def appealSum(self, s: str) -> int:
        pass


def run_tests() -> None:
    cases = [
        ("abbca", 28),
        ("code", 20),
        ("a", 1),
        ("aaaa", 10),
        ("ab", 4),
        ("aba", 9),
        ("abab", 16),
        ("abcabc", 46),
        ("abcdefghijklmnopqrstuvwxyz", 3276),
    ]
    solution = Solution()
    passed = 0

    for i, (s, expected) in enumerate(cases, 1):
        actual = solution.appealSum(s)
        ok = actual == expected
        passed += ok
        print(f"Case {i}: {'PASS' if ok else 'FAIL'} | actual={actual!r}, expected={expected!r}")

    print(f"{passed}/{len(cases)} passed")


if __name__ == "__main__":
    run_tests()
