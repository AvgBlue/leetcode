from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        pass


def run_tests():
    cases = [
        ([-5, 7, 0], 3500000),
        ([-4, -2, -1, -3], 1200000),
        ([0, 10, 0], 0),
        ([0, 0, 0], 0),
        ([1, 2, 3, 4], 1200000),
        ([-9, -1, 8, 0], 7200000),
        ([100000, -100000, 0], 1000000000000000),
        ([2, 2, 2], 400000),
    ]

    solution = Solution()
    passed = 0
    for i, (nums, expected) in enumerate(cases, 1):
        actual = solution.maxProduct(nums.copy())
        ok = actual == expected
        passed += ok
        print(f"Test {i}: {'PASS' if ok else 'FAIL'}")
        print(f"  nums: {nums}")
        print(f"  Expected: {expected}")
        print(f"  Actual:   {actual}")

    print(f"\nPassed {passed}/{len(cases)} tests.")


if __name__ == "__main__":
    run_tests()
