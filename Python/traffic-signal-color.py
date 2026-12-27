from collections import defaultdict


class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer==0:
            return "Green"
        elif timer==30:
            return "Orange"
        elif 30 < timer <= 90:
            return "Red"
        else:
            return "Invalid"



def run_tests() -> None:
    cases = [
        (60, "Red"),
        (5, "Invalid"),
        (0, "Green"),
        (1, "Invalid"),
        (29, "Invalid"),
        (30, "Orange"),
        (31, "Red"),
        (90, "Red"),
        (91, "Invalid"),
        (1000, "Invalid"),
    ]

    solution = Solution()
    passed = 0

    for i, (timer, expected) in enumerate(cases, 1):
        actual = solution.trafficSignal(timer)
        ok = actual == expected
        passed += ok
        print(f"Case {i}: {'PASS' if ok else 'FAIL'} | actual={actual!r}, expected={expected!r}")

    print(f"{passed}/{len(cases)} passed")


if __name__ == "__main__":
    run_tests()
