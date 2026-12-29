from typing import List


class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        pass


def run_tests():
    tests = [
        (2, [[0,1]], [2,3], 8),
        (3, [[0,1],[0,2]], [1,6,3], 25),
        (1, [], [7], 7),
        (3, [], [10,1,5], 41),
        (3, [[0,1],[1,2]], [9,6,1], 24),
        (4, [[0,2],[1,2],[2,3]], [8,2,5,7], 61),
        (4, [[0,1],[2,3]], [10,2,1,8], 59),
        (4, [], [4,4,4,4], 40),
        (5, [[0,3],[1,3],[2,4]], [3,9,2,8,5], 99),
        (5, [[4,0],[4,1],[0,2],[1,2],[2,3]], [5,1,4,8,6], 79),
    ]

    passed = 0
    for i, (n, edges, score, expected) in enumerate(tests, 1):
        actual = Solution().maxProfit(n, edges, score)
        ok = actual == expected
        passed += int(ok)
        print(f"Test {i}: {'PASS' if ok else 'FAIL'} | actual={actual}, expected={expected}")

    print(f"Passed {passed}/{len(tests)} tests")


if __name__ == "__main__":
    run_tests()
