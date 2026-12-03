import numpy as np

from itertools import combinations

from util import readgrid

grid = np.array([[{"#": 1, ".": 0}[x] for x in row] for row in readgrid()])

squares = set()

all_trees = np.argwhere(grid == 1)
set_all_trees = set(repr(x) for x in all_trees)
for t1, t2 in combinations(all_trees, 2):
    # t2 is guaranteed to be further to the right and down from t1
    t1_y, t1_x = t1
    t2_y, t2_x = t2
    dy = t2_y - t1_y
    dx = t2_x - t1_x
    t3 = t2 + (dx, -dy)  # displaced down by dx, and to the left by dy
    t4 = t1 + (dx, -dy)
    if repr(t3) in set_all_trees and repr(t4) in set_all_trees:
        square = tuple(sorted(tuple(map(int, x)) for x in (t1, t2, t3, t4)))
        squares.add(square)

print(len(squares))
