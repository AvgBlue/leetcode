from collections import Counter


class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        states = [False] * 101

        for bulb in bulbs:
            states[bulb] = not states[bulb]

        return [i for i in range(1, 101) if states[i]]
        
        


def run_tests() -> None:
    cases = [
        ([10, 30, 20, 10], [20, 30]),
        ([100, 100], []),
        ([1], [1]),
        ([100], [100]),
        ([7, 7, 7], [7]),
        ([5, 3, 1], [1, 3, 5]),
        ([2, 1, 2, 1], []),
        ([99, 1, 100, 99, 2, 100, 99], [1, 2, 99]),
        ([42] * 100, []),
        (list(range(100, 0, -1)), list(range(1, 101))),
    ]

    solution = Solution()
    passed = 0

    for i, (bulbs, expected) in enumerate(cases, 1):
        actual = solution.toggleLightBulbs(bulbs.copy())
        ok = actual == expected
        passed += ok
        print(f"Case {i}: {'PASS' if ok else 'FAIL'} | actual={actual!r}, expected={expected!r}")

    print(f"{passed}/{len(cases)} passed")


if __name__ == "__main__":
    run_tests()
