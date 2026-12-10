from collections import deque
from functools import cache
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


def shortest_simultaneous_path(map, srcs, dsts):
    frontier = []
    heapq.heappush(frontier, (0, srcs))
    came_from = {srcs: srcs}
    cost_so_far = {srcs: 0}

    @cache
    def shortest_shelter_dist(src):
        return len(bfs(map, src)) - 1

    while frontier:
        _prio, currs = heapq.heappop(frontier)
        if currs == dsts:
            break
        neighbors = []
        for dirn in vec2.cardinal_directions():
            neighbors.append(tuple(curr + dirn if grid_get(map, curr + dirn) != "#" else curr for curr in currs))
        for nb in neighbors:
            cost_this_way = cost_so_far[currs] + max(curr != nb_curr for curr, nb_curr in zip(currs, nb))
            if nb not in cost_so_far or cost_this_way < cost_so_far[nb]:
                cost_so_far[nb] = cost_this_way
                prio = cost_this_way + max(shortest_shelter_dist(nb_curr) for nb_curr in nb)
                heapq.heappush(frontier, (prio, nb))
                came_from[nb] = currs
    return cost_so_far[dsts]


maps = [readgrid(lines=group) for group in readgroups()]

minimums = []

for map in maps:
    # display_grid(map)
    robots = [vec2(x, y) for y, row in enumerate(map) for x, cell in enumerate(row) if cell == "@"]
    shelters = [bfs(map, robot)[-1] for robot in robots]
    minimums.append(shortest_simultaneous_path(map, tuple(robots), tuple(shelters)))

print(minimums)
print(math.prod(minimums))
