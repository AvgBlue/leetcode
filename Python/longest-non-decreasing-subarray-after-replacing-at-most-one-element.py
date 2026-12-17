from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        len_nums = len(nums)
        if len_nums == 1:
            return 1

        pref = [1] * len_nums

        pref = [1] * len_nums
        length = 1

        for i in range(1, len_nums):
            if nums[i-1] <= nums[i]:
                length += 1
            else:
                pref[i-length:i] = [length] * length
                length = 1
        pref[len_nums-length:] = [length] * length

        result = max(pref)

        if result == len_nums:
            return result

        result += 1

        for i in range(1, len_nums-1):
            if (
                (nums[i-1] > nums[i] or nums[i] > nums[i+1])
                and nums[i-1] <= nums[i+1]
            ):
                if result < pref[i-1] + pref[i+1]:
                    result = pref[i-1] + pref[i+1]

        return result


def run_tests():
    cases = [
        ([10, 12, 100, 14, 16, 18,1, 2, 3, 4, 99, 6, 7, 8, 9, 10], 10),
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
