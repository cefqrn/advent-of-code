from enum import Enum, auto
from functools import partial
from math import inf
from re import findall
from collections import Counter, defaultdict, deque
from itertools import pairwise, islice
# from itertools import batched  # 3.12+, breaks on pypy
from operator import add, sub, mul

with open("input") as f:
    s = f.read()

result = 0
grid = {}
data = []

lines = s.splitlines()



instructions = []

class Instruction(Enum):
    ADD = auto()
    SUB = auto()


for line in lines:
    # if "if" in line:
    #     a, b = line.split(" if ")
    #     line = "if "+b + ":" + a

    words = line.split(" ")
    instructions.append(words)


def add_to_all(v, s):
    return tuple(map(partial(add, s), v))


clear = {2026}
while instructions:
    print(len(instructions), len(clear))

    print(sorted(clear))
    # print(clear)
    words = instructions.pop()
    new_clear = set()
    for r in clear:
        nr = []
        match words:
            case "acc", "=", "acc", "+", b:
                b = int(b)
                nr = r - b,
            case "acc", "=", a, "-", "acc":
                # k = z - acc -> acc = z - k
                a = int(a)
                nr = a - r,
            case "acc", "=", "acc", "+", b, "if", "acc", "<", n:
                b = int(b)
                n = int(n)

                # add what's under and would go into the range
                if r - b < n:
                    nr.append(r - b)
                if r >= n:
                    nr.append(r)

            case "acc", "=", "acc", "+", b, "if", "acc", ">", n:
                b = int(b)
                n = int(n)

                if r - b > n:
                    nr.append(r - b)
                if r <= n:
                    nr.append(r)

            case "acc", "=", a, "-", "acc", "if", "acc", "<", n:
                a = int(a)
                n = int(n)

                if a - r < n:
                    nr.append(a - r)
                if r >= n:
                    nr.append(r)

            case "acc", "=", a, "-", "acc", "if", "acc", ">", n:
                a = int(a)
                n = int(n)
                if a - r > n:
                    nr.append(a - r)
                if r <= n:
                    nr.append(r)

            case z:
                raise ValueError

        new_clear.update(nr)

    clear = new_clear
    # print(clear, words)

result = len(clear)

print(result)
