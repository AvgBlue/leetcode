from typing import List


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        pass


def run_tests():
    cases = [
        ([9, 7, 5, 10, 1], 5),
        ([1, 2, 6, 7], 3),
        ([4, 4, 4, 4], 4),
        ([1, 4, 7, 10], 4),
        ([9, 2, 3, 4, 5], 5),
        ([5, 7, 9, 11, 2], 5),
        ([8, 8, 1, 8, 8], 5),
        ([1, 1, 2, 3, 4, 5], 6),
    ]
    solution = Solution()
    passed = 0
    for i, (nums, expected) in enumerate(cases, 1):
        actual = solution.longestArithmetic(nums.copy())
        ok = actual == expected
        passed += ok
        print(f"Test {i}: {'PASS' if ok else 'FAIL'} | "
              f"nums={nums}, actual={actual}, expected={expected}")
    print(f"Passed {passed}/{len(cases)} tests")


if __name__ == "__main__":
    run_tests()
