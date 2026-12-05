#!/usr/bin/python3

with open('5.in') as f:
    buttons = [x.strip('[]') for x in f.read().split()]

def apply(state : list, button : str):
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


