class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        pass


def run_tests() -> None:
    cases = [
        ("abc", 2, 1),
        ("aabb", 2, 0),
        ("yyyzz", 1, 2),
        ("a", 1, 0),
        ("abcdef", 1, 5),
        ("aaaaabbbcc", 2, 2),
        ("abcabcabc", 2, 3),
        ("abcdefghijklmnop", 15, 1),
    ]
    solution = Solution()
    passed = 0

    for i, (s, k, expected) in enumerate(cases, 1):
        actual = solution.minDeletion(s, k)
        ok = actual == expected
        passed += ok
        print(f"Case {i}: {'PASS' if ok else 'FAIL'} | actual={actual!r}, expected={expected!r}")

    print(f"{passed}/{len(cases)} passed")


if __name__ == "__main__":
    run_tests()
