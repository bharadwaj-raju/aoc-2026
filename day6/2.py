from collections import defaultdict, deque

import numpy as np

from util import readlines, vec2, inputkind

conn = defaultdict(list)
for line in readlines():
    src, dsts = line.split("-")
    for dst in dsts.split(","):
        src = int(src)
        dst = int(dst)
        conn[src].append(dst)
        conn[dst].append(src)


def degree(conn, x):
    return len(conn[x])


coords = {
    1: vec2(47, 30),
    2: vec2(29, 59),
    3: vec2(56, 35),
}

if inputkind() == "small":
    coords = {
        1: vec2(11, 20),
        2: vec2(10, 22),
        3: vec2(12, 20),
    }

target = 2026 if inputkind() == "full" else 7


corners = [x for x in conn if degree(conn, x) == 2]


# thanks amitp :)
def bfs(conn, src, dst):
    frontier = deque()
    frontier.append(src)
    came_from = {}
    came_from[src] = src
    while frontier:
        curr = frontier.popleft()
        if curr == dst:
            break
        for nxt in conn[curr]:
            if nxt not in came_from:
                frontier.append(nxt)
                came_from[nxt] = curr
    if dst in came_from:
        path = [dst]
        while path[-1] != src:
            path.append(came_from[path[-1]])
        return path[::-1]
    return []


virt_coords = {}
virt_origin_corner = corners[0]
virt_coords[virt_origin_corner] = vec2(0, 0)

vo_to_corners = [bfs(conn, virt_origin_corner, c) for c in corners[1:]]

# se will be on the diagonal, hence longer path than ne/sw
corner_virt_ne, corner_virt_sw, corner_virt_se = sorted(
    corners[1:], key=lambda c: len(bfs(conn, virt_origin_corner, c))
)

for i, p in enumerate(bfs(conn, virt_origin_corner, corner_virt_ne)):
    virt_coords[p] = vec2(i, 0)

for i, p in enumerate(bfs(conn, virt_origin_corner, corner_virt_sw)):
    virt_coords[p] = vec2(0, i)

virt_o_to_ne = bfs(conn, virt_origin_corner, corner_virt_ne)
virt_o_to_sw = bfs(conn, virt_origin_corner, corner_virt_sw)

virt_ne_to_se = bfs(conn, corner_virt_ne, corner_virt_se)

for y, (c1, c2) in enumerate(zip(virt_o_to_sw, virt_ne_to_se)):
    for x, p in enumerate(bfs(conn, c1, c2)):
        virt_coords[p] = vec2(x, y)

assert len(virt_coords) == len(conn)

r_virt = np.array([[*virt_coords[p], 1] for p in (1, 2, 3)], dtype=np.float64)
r_real = np.array([[*coords[p], 1] for p in (1, 2, 3)], dtype=np.float64)

xform = np.linalg.solve(r_virt, r_real)

for x in (1, 2, 3):
    assert (([*virt_coords[x], 1] @ xform)[:2] == coords[x]).all()

target_real = ([*virt_coords[target], 1] @ xform)[:2]
print(target_real)
