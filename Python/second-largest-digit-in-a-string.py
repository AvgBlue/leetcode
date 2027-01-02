class Solution:
    def secondHighest(self, s: str) -> int:
        pass


def run_tests():
    cases = [
        ("dfa12321afd", 2),
        ("abc1111", -1),
        ("abc", -1),
        ("0", -1),
        ("10", 0),
        ("9876543210", 8),
        ("9a9b8c8", 8),
        ("a7b0c7", 0),
        ("123abc45", 4),
        ("a" * 498 + "09", 0),
    ]
    passed = 0
    for i, (s, expected) in enumerate(cases, 1):
        actual = Solution().secondHighest(s)
        success = actual == expected
        passed += success
        print(f"Test {i}: {'PASS' if success else 'FAIL'} | actual={actual!r} | expected={expected!r}")
    print(f"Passed {passed}/{len(cases)} tests")


if __name__ == "__main__":
    run_tests()
