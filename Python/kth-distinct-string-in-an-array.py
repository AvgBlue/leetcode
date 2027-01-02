class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count_dict={}
        for c in arr:
            if c not in count_dict:
                count_dict[c]=1
            else:
                count_dict[c]+=1
        arr_set=list(set(arr))
        arr_set.sort(key=lambda c:count_dict[c])
        print(count_dict)
        print(arr_set)
        if len(arr_set)>k:
            return arr_set[k-1]
        else:
            return arr_set[-1]


def run_tests():
    tests = [
        (["d","b","c","b","c","a"], 2, "a"),
        (["aaa","aa","a"], 1, "aaa"),
        (["a","b","a"], 3, ""),
        (["x"], 1, "x"),
        (["a","a"], 1, ""),
        (["a","b","c"], 3, "c"),
        (["a","b","a","c","d","d"], 2, "c"),
        (["z","a","b","z","b"], 1, "a"),
        (["aa","b","aa","c"], 3, ""),
        (["a","b","c","a","d","e","c"], 3, "e"),
    ]

    solution = Solution()
    passed = 0
    for i, (arr, k, expected) in enumerate(tests, 1):
        actual = solution.kthDistinct(arr.copy(), k)
        ok = actual == expected
        passed += ok
        print(f"Case {i}: {'PASS' if ok else 'FAIL'}")
        print(f"  Actual: {actual!r}, Expected: {expected!r}")

    print(f"\nPassed {passed}/{len(tests)} tests")


if __name__ == "__main__":
    run_tests()
