import numpy as np
from scipy.signal import fftconvolve

from util import readgrid

grid = np.array([[{"#": 1, ".": 0}[x] for x in row] for row in readgrid()])

squares = 0

for square_width in range(1, len(grid) + 1):
    mask = np.zeros((square_width, square_width))
    mask[0, 0] = 1
    mask[0, -1] = 1
    mask[-1, 0] = 1
    mask[-1, -1] = 1
    squares += (np.isclose(fftconvolve(mask, grid), 4)).sum()

print(squares)
