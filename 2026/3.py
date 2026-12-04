#!/usr/bin/python3

from itertools import product

with open('3.in') as f:
    lines = f.read().splitlines()

h = len(lines)
w = len(lines[0])

def res(tilt=False):
    r = 0
    for (i, j) in product(range(w), range(h)):
        if lines[i][j] == '.': continue
        for o1 in range(1, min(w-i, h-j)):
            for o2 in range(min(i+1, h-o1-j)) if tilt else [0]:
                if all(x == '#' for x in (lines[i+o1][j+o2], lines[i-o2][j+o1], lines[i+o1-o2][j+o1+o2])):
                    r += 1
    return r

print(res())
print(res(tilt=True))

