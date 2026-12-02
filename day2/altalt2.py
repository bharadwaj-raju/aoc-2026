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


max_dist_program = sorted(program, key=program_distance, reverse=True)

print("".join(max_dist_program))
print(program_distance(max_dist_program))
