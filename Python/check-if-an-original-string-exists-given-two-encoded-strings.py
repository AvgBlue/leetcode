class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        pass


def run_tests() -> None:
    cases = [
        ("internationalization", "i18n", True),
        ("l123e", "44", True),
        ("a5b", "c5b", False),
        ("a", "a", True),
        ("a", "b", False),
        ("1", "a", True),
        ("2", "a", False),
        ("ab", "a1", True),
    ]
    solution = Solution()
    passed = 0

    for i, (s1, s2, expected) in enumerate(cases, 1):
        actual = solution.possiblyEquals(s1, s2)
        ok = actual is expected
        passed += ok
        print(f"Case {i}: {'PASS' if ok else 'FAIL'} | actual={actual!r}, expected={expected!r}")

    print(f"{passed}/{len(cases)} passed")


if __name__ == "__main__":
    run_tests()
