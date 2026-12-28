class Solution:
    def minLights(self, lights: list[int]) -> int:
        pass


def run_tests():
    solution = Solution()
    cases = [
        ([0,0,0,0], 2),
        ([0,0,0,2,0], 1),
        ([0], 1),
        ([1], 0),
        ([0,0,0], 1),
        ([0,0,0,0,0,0,0], 3),
        ([0,1,0], 0),
        ([0,0,0,0,1,0,0,0,0], 2),
        ([0,3,0,0,0,0,1,0], 0),
        ([0,0,1,0,0], 2),
    ]
    passed = 0
    for index, (lights, expected) in enumerate(cases, 1):
        try:
            actual = solution.minLights(lights.copy())
            success = actual == expected
            passed += success
            print(f"Test {index}: {'PASS' if success else 'FAIL'} | lights={lights} | expected={expected} | actual={actual}")
        except Exception as exc:
            print(f"Test {index}: FAIL | lights={lights} | expected={expected} | error={exc}")
    print(f"Passed {passed}/{len(cases)} tests")


if __name__ == "__main__":
    run_tests()
