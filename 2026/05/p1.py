from re import findall
from collections import Counter, defaultdict, deque
from itertools import pairwise, islice, product
# from itertools import batched  # 3.12+, breaks on pypy
from operator import add, sub, mul

with open("input") as f:
    s = f.read()
result = 0


def evaluate(words):
    value = 0
    for word in words:
        print(word)
        if word[1] == "*":
            value *= int(word[2:-1])
        elif word[1] == "/":
            value //= int(word[2:-1])
        elif "->" in word:
            i = word.index("-")
            value = int(str(value).replace(word[1:i], word[i+2:-1]))
        elif "oct" in word:
            value = int(f"{value:o}")
        elif "bksp" in word:
            value = int(str(value)[:-1] or "0")
        else:
            new = str(int(word[1:-1]))
            if not value:
                value = int(new)
            else:
                value = int(str(value) + new)
    return value
grid = {}
data = {}
lines = s.splitlines()
height = len(lines)
for y, line in enumerate(lines):
    width = len(line)
    for x, c in enumerate(line):
        grid[x, y] = c

    # left, right = line.split(":")
    # left, right = line.split("=")

    words = line.split(" ")
    # digits = tuple(map(int, findall(r"[+-]?\d+", line)))






seen = set()
for i in range(1, 3+1):
    for p in product(words, repeat=i):
        seen.add(evaluate(p))



print(sum(seen))

