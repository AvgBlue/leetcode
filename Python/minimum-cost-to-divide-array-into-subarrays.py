from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        pass


def run_tests() -> None:
    cases = [
        ([3, 1, 4], [4, 6, 6], 1, 110),
        ([4, 8, 5, 1, 14, 2, 2, 12, 1], [7, 2, 8, 4, 2, 2, 1, 1, 2], 7, 985),
        ([1], [1], 1, 2),
        ([1000], [1000], 1000, 2000000),
        ([2, 2], [3, 3], 1000, 6024),
        ([1, 100], [100, 1], 1, 303),
        ([1, 10, 100], [100, 10, 1], 1, 444),
        ([2, 1], [1, 1], 1, 8),
    ]

    solution = Solution()
    passed = 0
    for i, (nums, cost, k, expected) in enumerate(cases, 1):
        actual = solution.minimumCost(nums, cost, k)
        ok = actual == expected
        passed += int(ok)
        status = "PASS" if ok else "FAIL"
        print(f"Case {i}: {status} (actual={actual!r}, expected={expected})")

    print(f"{passed}/{len(cases)} tests passed")


if __name__ == "__main__":
    run_tests()
