class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        len_nums=len(nums)
        min_stack = []
        max_stack = []

        for i, val in enumerate(nums):
            while min_stack and  val < min_stack[-1][1]:
                min_stack.pop()
            min_stack.append((i, val))
            while max_stack and  max_stack[-1][1] < val:
                max_stack.pop()
            max_stack.append((i, val))
            print(f"""
            min : {min_stack} 
            max : {max_stack}""")
        
        
        sum=0
        for i in range(len_nums):
            last_max=nums[i]
            last_min=nums[i]
            for j in range(i,len_nums):
                val = nums[j]
                if  last_max < val:
                    last_max = val
                elif val < last_min:
                    last_min = val
                sum+=last_max-last_min
        return sum


def run_tests():
    cases = [
        # ([1, 2, 3], 4),
        # ([1, 3, 3], 4),
        ([4, -2, -3, 4, 1], 59),
        # ([-7], 0),
        # ([2, 2, 2, 2], 0),
        # ([3, 2, 1], 4),
        # ([-1000000000, 1000000000], 2000000000),
        # ([2, 1, 2], 3),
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
