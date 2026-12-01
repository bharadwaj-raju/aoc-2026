from collections import Counter
from functools import reduce

from util import readlines

ids = readlines()
id_freqs = Counter(ids)
top3 = id_freqs.most_common()[-3:]
print(reduce(lambda x, y: x * y, [int(id) for id, _count in top3], 1))
