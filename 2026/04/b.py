from itertools import batched, count, zip_longest

with open("input") as f:
    s = f.read()

lines = s.splitlines()

for part in lines, ["".join(lines)]:
    result = 0
    for line in part:
        for i in count(1):
            for s in map(set, zip_longest(*batched(line, i), fillvalue="?")):
                if len(s - {"?"}) > 1:
                    break
            else:
                result += i
                break
    print(result)
