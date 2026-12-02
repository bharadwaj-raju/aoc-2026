from itertools import cycle
from collections import Counter

from util import readtext

program = readtext().strip()


def program_distance(program: str | list[str]) -> int:
    program_done = 0
    distance = 0
    for distance, waypoint in enumerate(cycle("roygbv")):
        if program[program_done] == waypoint:
            program_done += 1
        if program_done == len(program):
            break

    # we need to go to the *next* r, even if we start on r
    if program[0] == "r":
        distance += len("roygbv")

    return distance


waypoints = "roygbv"
relative_distances = {}
for i, waypoint in enumerate(waypoints):
    for j, other_waypoint in enumerate(waypoints):
        d = j - i if j > i else len(waypoints) - i + j
        relative_distances[waypoint, other_waypoint] = d

# print(relative_distances)

pos = "r"
to_visit = Counter(program)
max_dist_program = []
while +to_visit:
    furthest = max(+to_visit, key=lambda wp: relative_distances[pos, wp])
    to_visit[furthest] -= 1
    pos = furthest
    max_dist_program.append(pos)

print("".join(max_dist_program))
print(program_distance(max_dist_program))
