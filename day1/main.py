#!/usr/bin/python3
from collections import OrderedDict
with open ('./input.txt') as f:
    lines = f.readlines()
    lines = [line.strip() for line in lines]

d = OrderedDict()

for line in lines:
    if line in d:
        d[line] = d[line] + 1
    else:
        d[line] = 1

d_sorted = OrderedDict(sorted(d.items(), key=lambda kv: kv[1]))
most_common = list(d_sorted.items())[-3:]

m_ans = 1
for i in most_common:
    m_ans *= int(i[0])

least_common = list(d_sorted.items())[:3]

l_ans = 1
for i in least_common:
    l_ans *= int(i[0])

print("Most common product:", m_ans, "\nLeast common product:", l_ans)