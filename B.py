from typing import List



def find_bad_triangle(nums: List[int]) -> None:
    if len(nums) < 3:
        print(-1)
        return
    if nums[0] + nums[1] <= nums[-1]:
        print(1, 2, len(nums))
        return
    print(-1)
    return

n_cases = int(input())

all_nums = []
for _ in range(n_cases):
    n = int(input())
    nums = [int(num) for num in input().split()]
    find_bad_triangle(nums)
