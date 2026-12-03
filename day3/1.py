import numpy as np

from itertools import combinations

from util import readgrid

grid = np.array([[{"#": 1, ".": 0}[x] for x in row] for row in readgrid()])

squares = 0

for y, row in enumerate(grid):
    trees_on_row = np.argwhere(row == 1).flatten()
    for t1, t2 in combinations(trees_on_row, 2):
        d = t2 - t1
        if y + d >= len(grid):
            continue

        if grid[y + d][t1] == 1 and grid[y + d][t2] == 1:
            squares += 1

print(squares)
