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


# we start at r, so furthest from us is r again
# so we need a bunch of rs, then next-furthest, i.e. vs
# then bs, gs, so on. in reverse order from oygbv.
waypoint_counts = Counter(program)
max_dist_program = []
for ideal_waypoint in "r" + "oygbv"[::-1]:
    max_dist_program.extend(ideal_waypoint * waypoint_counts[ideal_waypoint])
print(program_distance(max_dist_program))
