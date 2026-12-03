#!/usr/bin/python3

from itertools import product

with open('3.in') as f:
    lines = f.read().splitlines()

h = len(lines)
w = len(lines[0])

r1 = 0
for (i, j) in product(range(w), range(h)):
    if lines[i][j] == '.': continue
    m = min(w-i, h-j)
    for o in range(1, m):
        if all(x == '#' for x in (lines[i+o][j], lines[i][j+o], lines[i+o][j+o])):
            r1 += 1

print(r1)
