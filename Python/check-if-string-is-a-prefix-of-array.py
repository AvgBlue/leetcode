class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        pass


def run_tests() -> None:
    cases = [
        ("iloveleetcode", ["i", "love", "leetcode", "apples"], True),
        ("iloveleetcode", ["apples", "i", "love", "leetcode"], False),
        ("a", ["a"], True),
        ("a", ["ab"], False),
        ("abc", ["ab", "cd"], False),
        ("aaa", ["a", "a", "a"], True),
        ("abc", ["a", "b"], False),
        ("abc", ["abc", "def"], True),
    ]

    solution = Solution()
    passed = 0
    for i, (s, words, expected) in enumerate(cases, 1):
        actual = solution.isPrefixString(s, words)
        ok = actual == expected
        passed += int(ok)
        status = "PASS" if ok else "FAIL"
        print(f"Case {i}: {status} (actual={actual!r}, expected={expected})")

    print(f"{passed}/{len(cases)} tests passed")


if __name__ == "__main__":
    run_tests()
