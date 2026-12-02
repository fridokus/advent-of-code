#!/usr/bin/python3

from collections import defaultdict
from functools import reduce
import heapq

with open('1.in') as f:
    lines = f.read().splitlines()

d = defaultdict(int)
for line in lines:
    d[int(line)] += 1

top_3 = heapq.nlargest(3, d, key=d.get)
print(reduce(lambda a, b: a*b, top_3))
