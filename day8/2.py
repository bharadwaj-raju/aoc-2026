from collections import defaultdict
import math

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

far_start = start + 100_000_000_000_000

orig_seed = seed


n = 1
# src_cpys = []
while len(seed) < 100:  # orig_seed not in seed[len(orig_seed) :]:
    # cpy = len(seed)
    # copied_block = seed[(n - 1) : (n - 1) + n]
    seed = seed + seed[(n - 1) : (n - 1) + n][::-1]
    # src_cpys.append((n - 1, cpy, copied_block))
    n += 1

# In [16]: for src, cpy in src_cpys:
#     ...:     print(src, cpy, intsum(src) + 5)
#     ...:
# 0 5 5
# 1 6 6
# 2 8 8
# 3 11 11
# 4 15 15
# 5 20 20
# 6 26 26
# 7 33 33
# 8 41 41
# 9 50 50
# 10 60 60
# 11 71 71
# 12 83 83
# 13 96 96
# 14 110 110
# 15 125 125

# where intsum == sum of first n natural numbers == n*(n+1)//2
#
# so, we need to find the source chunk for 100 billion whatever
# then reduce it until we get a manageable-to-compute source chunk


# 10
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeaccedceacbedeaccbedceacbedeaaacbedceacbedeccaacbedceacbededccaacbedceacbe
# dceacbed


# a b c d e a c b e d c c a e d e b c a e c d e b c a a c c d
# 0 1 2 3 4 5 6 7 8 9 1011121314151617181920212223242526272829
# 0 1 2 3 4 0 2 1 4 3 2 2 0 4 3 4 1 2 0 4 2 3 4 1 2 0 0 2 2 3

# In [1]: n
# Out[1]: 10

# In [2]: inver_K
# Out[2]: 55

# In [3]: seed[n:n+length]
# Out[3]: 'ccaedebc'

# In [4]: seed[n + (K - inver_K) : n + (K - inver_K) + length]
# Out[4]: 'ebcaecde'

# In [5]: seed[n : n + length][::-1]
# Out[5]: 'cbedeacc'

# In [6]: length
# Out[6]: 8

# In [7]: seed[n : n + length + (K - inver_K)][::-1]
# Out[7]: 'edceacbedeacc'

# In [8]: seed[n : n + length + (K - inver_K)][::-1]
# Out[8]: 'edceacbedeacc'

# In [9]: K - inver_K
# Out[9]: 5

# In [10]: seed[n : n + length + (K - inver_K)][::-1][:-(K - inver_K)]
# Out[10]: 'edceacbe'

# In [11]: seed[n : n + length + (K - inver_K)][::-1][:-(K - inver_K - 1)]
# Out[11]: 'edceacbed'

# In [12]: seed[n : n + length + (K - inver_K)][::-1][:-(K - inver_K - 1)][1:]
# Out[12]: 'dceacbed'

# In [13]:


# K = 60
# n = (-1 + math.isqrt(8 * K - 39)) // 2
# inver_K = n * (n + 1) // 2
# print(n)


def get(seed, pos):
    K = pos
    # chunk which has position K is taken from chunk starting at position n
    # where S(n) + len(orig_seed) = K
    # where S(n) = sum of first n natural numbers = n * (n + 1) // 2
    n = (-1 + math.isqrt(8 * (K - len(orig_seed) + 1))) // 2
    inver_K = n * (n + 1) // 2 + len(orig_seed)
    kd = K - inver_K
    # src_chunk = "".join(get(seed, i) for i in range(n, n + (n + 1)))
    idx = 2 * n - kd
    if idx < len(seed):
        return seed[idx]
    return get(seed, idx)


print("".join(get(seed, far_start - 1 + i) for i in range(length)))


# for i in range(1, 125):
#     assert get(seed, i) == seed[i]


# def get_one(seed, start):
#     K = start
#     n = (-1 + math.isqrt(8 * (K - len(orig_seed) + 1))) // 2
#     inver_K = n * (n + 1) // 2 + 5
#     kd = K - inver_K
#     return get_proper(seed, n, n)


# def get(seed, start, length, d=-1):
#     K = start
#     n = (-1 + math.isqrt(8 * K - 39)) // 2
#     inver_K = n * (n + 1) // 2 + 5
#     kd = K - inver_K

#     # return seed[n : n + length + (K - inver_K)][::-1][: -(K - inver_K - 1)][1:]
#     g = get_proper(seed, n + len(orig_seed) - kd + d, length)[::-1]
#     if kd > length:
#         # on a boundary between chunks
#         g += "|" + get_proper(seed, n + length, length * 2)[::-1]
#         # return g[2 * (kd - 5) :]
#         return None
#     return g


# def get_proper(seed, start, length):
#     return seed[start - 1 : start + length - 1]


# print(seed)
# print(seed[start - 1 : start + length - 1])

# print("\n\n")
# sample = seed[:30]
# print(" ".join(sample))
# print("".join(f"{x:<2}" for x in range(len(sample))))
# print("".join(f"{orig_seed.index(c):<2}" for c in sample))
# positions = []
# for i in range(len(seed)):
#     if seed[i:].startswith(seed[start - 1 : start + length - 1]):
#         print(i, seed[i : i + (2 * length) - 1])
#         positions.append(i)

# print(list(b - a for a, b in pairwise(positions)))

# xstart = positions[-1]
# diff = list(b - a for a, b in pairwise(positions))[-1]
# while xstart < 100000000000000 + start:
#     xstart += diff
#     diff += 1
# print(xstart - (diff - 1), diff)
