from collections import deque
import heapq
import math

from util import display_grid, readgroups, readgrid, grid_get, vec2


def bfs(map, src):
    frontier = deque()
    frontier.append(src)
    came_from = {}
    came_from[src] = src
    dst = None
    while frontier:
        curr = frontier.popleft()
        if grid_get(map, curr) == "S":
            dst = curr
            break
        for nxt in curr.cardinal_neighbors():
            if grid_get(map, nxt) == "#":
                continue
            if nxt not in came_from:
                frontier.append(nxt)
                came_from[nxt] = curr
    if dst in came_from:
        path = [dst]
        while path[-1] != src:
            path.append(came_from[path[-1]])
        return path[::-1]
    raise ValueError(f"no path from {src} to {dst}")


maps = [readgrid(lines=group) for group in readgroups()]

minimums = []

for map in maps:
    display_grid(map)
    robots = [vec2(x, y) for y, row in enumerate(map) for x, cell in enumerate(row) if cell == "@"]
    minimums.append(sum([len(bfs(map, robot)) - 1 for robot in robots]))

print(minimums)
print(math.prod(minimums))
