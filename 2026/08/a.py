from math import isqrt

with open("input") as f:
    s = f.read()

lines = s.splitlines()
for line in lines:
    left, right = line.split(": ")
    words = line.split(" ")
    if "Seed" in line:
        seed = right
    elif "start" in line:
        start = int(right)
    elif "length" in line:
        length = int(right)

def letter_from_index(i):
    if i < len(seed):
        return seed[i]

    """
    k = n(n-1)//2  (sum of numbers < n)
    2k = n(n-1)
    n^2 - n - 2k = 0
    n = (1 +- sqrt(1+4*2k))//2
    """
    past_seed = i - len(seed)
    iteration = (1 + isqrt(1 + 4 * 2*past_seed))//2
    left = past_seed - iteration*(iteration-1)//2

    return letter_from_index((iteration-1) + iteration-(left+1))

for initial in start, start+100000000000000:
    result = ""
    for i in range(initial, initial+length):
        result += letter_from_index(i-1)

    print(result)
