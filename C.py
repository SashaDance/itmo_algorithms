from typing import List

n_cases = int(input())

def possible_to_make_equal_strings(strings: List[str]) -> bool:
    letters = {}
    n = len(strings)
    for s in strings:
        for ch in s:
            if ch not in letters:
                letters[ch] = 1
            else:
                letters[ch] += 1

    for val in letters.values():
        if val % n != 0:
            return False
        
    return True

for _ in range(n_cases):
    n = int(input())
    strings = []
    for i in range(n):
        strings.append(input())
    if possible_to_make_equal_strings(strings):
        print('YES')
    else:
        print('NO')