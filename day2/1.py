from itertools import cycle

from util import readtext

program = readtext().strip()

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

print(distance)
