from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        pass


def run_tests():
    cases = [
        ([1, 2, 3, 1, 2], 4),
        ([2, 2, 2, 2, 2], 5),
        ([7], 1),
        ([9, 7, 5, 3], 2),
        ([1, 2, 9, 3, 4], 5),
        ([1, 7, 0, 2, 3], 4),
        ([-3, -2, -2, 1], 4),
        ([1000000000, -1000000000, -1000000000], 3),
    ]

    solution = Solution()
    passed = 0
    for index, (nums, expected) in enumerate(cases, 1):
        actual = solution.longestSubarray(nums.copy())
        ok = actual == expected
        passed += ok
        print(f"Test {index}: {'PASS' if ok else 'FAIL'} | "
              f"nums={nums}, actual={actual}, expected={expected}")

    print(f"Passed {passed}/{len(cases)} tests")


if __name__ == "__main__":
    run_tests()
