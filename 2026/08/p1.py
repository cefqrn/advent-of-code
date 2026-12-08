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

for n in count(1):
    password += password[n-1:][:n][::-1]
    if len(p := password[start-1:start-1+length]) == length:
        break
    # if len(password) >= length:
    #     break

    print(password)

# print(password[:length])

print(password)

print(p)








# print(result)
