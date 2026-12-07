class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        len_mansters=len(hamsters)
        for i,c in enumerate(list(hamsters)):
            if not (c=='H' and ((i>0 and hamsters[i-1]=='.') or (i<len_mansters-1 and hamsters[i+1]=='.'))):
                return -1
                 
        return 0



def run_tests():
    cases = [
        ("H..H", 2),
        (".H.H.", 1),
        (".HHH.", -1),
        (".", 0),
        ("H", -1),
        ("H.H", 1),
        (".HH.", 2),
        ("H.H.H", 2),
    ]

    solution = Solution()
    passed = 0
    for index, (hamsters, expected) in enumerate(cases, 1):
        actual = solution.minimumBuckets(hamsters)
        ok = type(actual) is int and actual == expected
        passed += ok
        print(f"Case {index}: {'PASS' if ok else 'FAIL'}")
        print(f"  Input: {hamsters!r}")
        print(f"  Expected: {expected}")
        print(f"  Actual: {actual}")

    print(f"\n{passed}/{len(cases)} tests passed")


if __name__ == "__main__":
    run_tests()
