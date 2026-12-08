from util import readlines

seed = ""
start = 0
length = 0

for line in readlines():
    thing, value = line.split(": ")
    if thing == "Seed":
        seed = value
    elif thing == "Password start":
        start = int(value)
    elif thing == "Password length":
        length = int(value)


def transform(seed, n):
    return seed + seed[(n - 1) : (n - 1) + n][::-1]


i = 1
while len(seed) < start + length:
    seed = transform(seed, i)
    if i < 5:
        print(i, seed)
    i += 1

print(seed[start - 1 : start + length - 1])
