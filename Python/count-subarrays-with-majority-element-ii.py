class Solution:
    def countMajoritySubarrays(self, nums: list[int], target: int) -> int:
        len_nums=len(nums)

        prifix_sum=[0]*(len_nums+1)
        for i,num in enumerate(nums):
            prifix_sum[i+1]=prifix_sum[i]+(1 if num==target else -1)
        def sub_array_sum(a,b):
            return prifix_sum[b+1]-prifix_sum[a]
        result=0
        for i in range(len_nums):
            for j in range(i,len_nums):
                if sub_array_sum(i,j)>0:
                    result+=1

        return result


def run_tests():
    sol = Solution()

    tests = [
        (
            [1, 2, 2, 3],
            2,
            5,
        ),
        (
            [1, 1, 1, 1],
            1,
            10,
        ),
        (
            [1, 2, 3],
            4,
            0,
        ),
        (
            [2],
            2,
            1,
        ),
        (
            [2],
            1,
            0,
        ),
        (
            [2, 1, 2, 1, 2],
            2,
            6,
        ),
        (
            [1, 2, 1, 2, 1],
            1,
            6,
        ),
        (
            [5, 5, 1, 5, 2, 5],
            5,
            12,
        ),
    ]

    failed = 0

    for i, (nums, target, expected) in enumerate(tests, start=1):
        result = sol.countMajoritySubarrays(nums, target)

        print(
            f"Test {i}: nums={nums}, target={target}, "
            f"result={result}, expected={expected}"
        )

        if result == expected:
            print("Passed\n")
        else:
            print("FAILED\n")
            failed += 1

    print(f"{len(tests) - failed}/{len(tests)} tests passed")


if __name__ == "__main__":
    run_tests()