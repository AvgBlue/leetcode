# The isBadVersion API is provided by LeetCode.
# The local implementation below is only for testing.
_current_n = 0
_current_bad = 0


def isBadVersion(version: int) -> bool:
    if not 1 <= version <= _current_n:
        raise ValueError(f"Invalid version: {version}")
    return version >= _current_bad


class Solution:
    def firstBadVersion(self, n: int) -> int:
        left = 1
        right = n

        while left < right:
            mid = left + (right - left) // 2

            if isBadVersion(mid):
                right = mid
            else:
                left = mid + 1

        return left


def run_tests():
    global _current_n, _current_bad
    cases = [
        (5, 4, 4),
        (1, 1, 1),
        (2, 1, 1),
        (2, 2, 2),
        (10, 1, 1),
        (10, 10, 10),
        (100, 37, 37),
        (101, 50, 50),
        (2147483647, 2147483647, 2147483647),
        (2147483647, 1073741824, 1073741824),
    ]
    passed = 0
    for i, (n, bad, expected) in enumerate(cases, 1):
        _current_n, _current_bad = n, bad
        actual = Solution().firstBadVersion(n)
        success = actual == expected
        passed += success
        print(f"Test {i}: {'PASS' if success else 'FAIL'} | actual={actual!r} | expected={expected!r}")
    print(f"Passed {passed}/{len(cases)} tests")


if __name__ == "__main__":
    run_tests()
