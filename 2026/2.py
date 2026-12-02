#!/usr/bin/python3

with open('2.in') as f:
    program = list(f.read().strip())

colors = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
program = [colors.get(x) for x in program]

pos = r1 = 0
for p in program:
    r1 += (p - pos) % 6 or 6
    pos = p

print(r1)
r2 = sum(program.count(x) for x in range(6)) * 6 - 5
print(r2)
