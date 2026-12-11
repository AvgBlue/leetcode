class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        pass


def run_tests():
    cases = [
        ("cat", "chat", True),
        ("plane", "apple", False),
        ("a", "z", True),
        ("abc", "axc", True),
        ("abc", "zbyc", True),
        ("abc", "aabx", True),
        ("aaa", "aba", True),
        ("ab", "ba", False),
        ("abc", "ab", False),
        ("ace", "abcde", True),
    ]

    solution = Solution()
    passed = 0
    for index, (s, t, expected) in enumerate(cases, 1):
        actual = solution.canMakeSubsequence(s, t)
        ok = actual is expected
        passed += ok
        print(f"Case {index}: {'PASS' if ok else 'FAIL'}")
        print(f"  Input: s={s!r}, t={t!r}")
        print(f"  Expected: {expected}")
        print(f"  Actual: {actual}")

    print(f"\n{passed}/{len(cases)} tests passed")


if __name__ == "__main__":
    run_tests()
