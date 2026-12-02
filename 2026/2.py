#!/usr/bin/python3

with open('2.in') as f:
    program = list(f.read().strip())

for i in range(len(program)):
    if   program[i] == 'r': program[i] = 0
    elif program[i] == 'o': program[i] = 1
    elif program[i] == 'y': program[i] = 2
    elif program[i] == 'g': program[i] = 3
    elif program[i] == 'b': program[i] = 4
    elif program[i] == 'v': program[i] = 5

pos = r1 = 0
for p in program:
    r1 += (p - pos) % 6 or 6
    pos = p

print(r1)
r2 = sum(program.count(x) * 6 for x in range(6)) - 5
print(r2)

