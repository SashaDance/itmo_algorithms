
def calc_steps(a: int, b: int) -> int:
    diff = abs(b - a)
    num_steps = diff // 10
    return num_steps + int(diff % 10 != 0)

n_cases = int(input())

for _ in range(n_cases):
    a, b = [int(_) for _ in input().split()]
    print(calc_steps(a, b)) 