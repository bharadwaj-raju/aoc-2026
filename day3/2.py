import numpy as np

from itertools import combinations

from util import readgrid

grid = np.array([[{"#": 1, ".": 0}[x] for x in row] for row in readgrid()])

squares = 0

all_trees = np.argwhere(grid == 1)
set_all_trees = set(repr(x) for x in all_trees)
for t1, t2 in combinations(all_trees, 2):
    # t2 is guaranteed to be further to the right and down from t1
    t1_y, t1_x = t1
    t2_y, t2_x = t2
    dy = t2_y - t1_y
    dx = t2_x - t1_x
    if dx <= 0:
        continue
    t3 = t2 + (dx, -dy)  # displaced down by dx, and to the left by dy
    t4 = t1 + (dx, -dy)
    if not (0 <= t3[0] < len(grid) and 0 <= t3[1] < len(grid[0])):
        continue
    if not (0 <= t4[0] < len(grid) and 0 <= t4[1] < len(grid[0])):
        continue
    if grid[*t3] == 1 and grid[*t4] == 1:
        squares += 1

print(squares)
