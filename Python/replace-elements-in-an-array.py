class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        nums_dict = {num: i for i, num in enumerate(nums)}

        for old_val,new_val in operations:
            index=nums_dict[old_val]
            nums_dict[new_val]=index
            nums[index]=new_val

        return nums


def run_tests():
    cases = [
        ([1, 2, 4, 6], [[1, 3], [4, 7], [6, 1]], [3, 2, 7, 1]),
        ([1, 2], [[1, 3], [2, 1], [3, 2]], [2, 1]),
        ([7], [[7, 9]], [9]),
        ([4, 11, 2], [[11, 12], [12, 13], [13, 11]], [4, 11, 2]),
        ([9, 6, 3], [[6, 1]], [9, 1, 3]),
        ([1, 2], [[1, 1_000_000], [2, 1]], [1_000_000, 1]),
        ([8, 2, 5], [[2, 1], [8, 2], [5, 8], [1, 5]], [2, 5, 8]),
    ]

    solution = Solution()
    passed = 0
    for index, (nums, operations, expected) in enumerate(cases, 1):
        actual = solution.arrayChange(nums.copy(), [pair.copy() for pair in operations])
        ok = actual == expected
        passed += ok
        print(f"Case {index}: {'PASS' if ok else 'FAIL'}")
        print(f"  Input: nums={nums}, operations={operations}")
        print(f"  Expected: {expected}")
        print(f"  Actual: {actual}")

    print(f"\n{passed}/{len(cases)} tests passed")


if __name__ == "__main__":
    run_tests()
