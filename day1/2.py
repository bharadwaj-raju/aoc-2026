from collections import Counter
from math import prod

from util import readlines

ids = readlines()
id_freqs = Counter(ids)
top3 = id_freqs.most_common()[-3:]
print(prod([int(id) for id, _count in top3]))
