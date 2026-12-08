class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        pass


def run_tests():
    cases = [
        ([2, 5, 3, 9, 5, 3], 3),
        ([0], 0),
        ([7], 0),
        ([0, 0, 0], 0),
        ([0, 1], 1),
        ([5, 4, 0], 0),
        ([100000, 100000, 100000], 0),
        ([1, 0, 2], 0),
    ]

    solution = Solution()
    passed = 0
    for index, (nums, expected) in enumerate(cases, 1):
        actual = solution.minimumAverageDifference(nums.copy())
        ok = type(actual) is int and actual == expected
        passed += ok
        print(f"Case {index}: {'PASS' if ok else 'FAIL'}")
        print(f"  Input: {nums}")
        print(f"  Expected: {expected}")
        print(f"  Actual: {actual}")

    print(f"\n{passed}/{len(cases)} tests passed")


if __name__ == "__main__":
    run_tests()
