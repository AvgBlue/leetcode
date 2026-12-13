class Solution:
    def replaceDigits(self, s: str) -> str:
        pass


def run_tests():
    cases = [
        ("a1c1e1", "abcdef"),
        ("a1b2c3d4e", "abbdcfdhe"),
        ("z", "z"),
        ("z0", "zz"),
        ("q9", "qz"),
        ("a0c0z0", "aacczz"),
        ("a9q9b0z", "ajqzbbz"),
    ]

    solution = Solution()
    passed = 0
    for i, (s, expected) in enumerate(cases, 1):
        actual = solution.replaceDigits(s)
        ok = actual == expected
        passed += ok
        print(f"Test {i}: {'PASS' if ok else 'FAIL'}")
        print(f"  s: {s!r}")
        print(f"  Expected: {expected!r}")
        print(f"  Actual:   {actual!r}")

    print(f"\nPassed {passed}/{len(cases)} tests.")


if __name__ == "__main__":
    run_tests()
