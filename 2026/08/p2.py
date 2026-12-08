from functools import cache
from re import findall
from collections import Counter, defaultdict, deque
from itertools import count, pairwise, islice
# from itertools import batched  # 3.12+, breaks on pypy
from operator import add, sub, mul

with open("input") as f:
    s = f.read()

result = 0
grid = {}
data = []

lines = s.splitlines()
height = len(lines)
for y, line in enumerate(lines):
    # width = len(line)
    # for x, c in enumerate(line):
    #     grid[x, y] = c

    left, right = line.split(": ")
    # left, right = line.split("=")

    words = line.split(" ")
    digits = tuple(map(int, findall(r"[+-]?\d+", line)))

    if "Seed" in line:
        seed = right
    elif "start" in line:
        start, = digits
    elif "length" in line:
        length, = digits

print(seed, start, length)


password = seed


# from math import sqrt
# print(sqrt(100000000000000))


@cache
def letter_from_index(i):
    print(i)
    assert i >= 0
    if i < len(seed):
        return seed[i]

    left = i - len(seed)
    for n in count(1):
        if left < n:
            return letter_from_index((n-1) + n + ~left)

        left -= n

        # if total_length >= start:
        #     print(n)
        #     break

    return ""

start += 100000000000000

result = ""
for i in range(start, start+length):
    result += letter_from_index(i-1)

print(result)


