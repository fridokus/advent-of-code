#!/usr/bin/python3

from itertools import product

with open('5.in') as f:
    buttons = [x.strip('[]') for x in f.read().split()]

def apply(state : list, button : str):
    if not len(state): return state
    if '*' in button:
        return list(str(int(button[1:]) * int(''.join(state))))
    if '/' in button:
        return list(str(int(''.join(state)) // int(button[1:])))
    if '->' in button:
        return [button[-1] if x == button[0] else x for x in state]
    if button == 'oct':
        return list(oct(int(''.join(state)))[2:])
    if button == 'bksp':
        return state[:-1]
    if len(state) == 1 and state[0] == '0':
        return [button]
    return state + [button]

s = {'0'}
for combination in product(buttons, repeat=3):
    state = ['0']
    for button in combination:
        state = apply(state, button)
        s |= {''.join(state)}

r1 = sum(int(x) for x in s if x)
print(r1)

s = {'0'}
stack = ['0']
while stack:
    state = stack.pop()
    for button in buttons:
        next_state = apply(state, button)
        key = ''.join(next_state)
        if key in s or len(key) > 4:
            continue
        s.add(key)
        stack.append(next_state)

r2 = sum(int(x) for x in s if x)
print(r2)
