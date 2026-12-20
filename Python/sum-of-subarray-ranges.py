class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        pass


def run_tests():
    cases = [
        ([1, 2, 3], 4),
        ([1, 3, 3], 4),
        ([4, -2, -3, 4, 1], 59),
        ([-7], 0),
        ([2, 2, 2, 2], 0),
        ([3, 2, 1], 4),
        ([-1000000000, 1000000000], 2000000000),
        ([2, 1, 2], 3),
    ]

    solver = Solution()
    passed = 0
    for nums, expected in cases:
        actual = solver.subArrayRanges(nums.copy())
        ok = actual == expected
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}: {nums!r} -> {actual!r} (expected {expected!r})")

    print(f"{passed}/{len(cases)} tests passed")


if __name__ == "__main__":
    run_tests()
