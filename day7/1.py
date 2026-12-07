from functools import cache

from util import readlines, vec2

coords = {}
offsets = {}
midpts = {}

for line in readlines():
    if "is at" in line:
        loc, coordstr = line.split(" is at ")
        coords[loc] = vec2(*map(int, coordstr.split(",")))
    elif " from " in line:
        loc, _is, offsetstr, _from, offsetfrom = line.split(" ")
        offsets[loc] = (offsetfrom, vec2(*map(int, offsetstr.split(","))))
    elif "is between" in line:
        loc, others = line.split(" is between ")
        midpts[loc] = tuple(others.split(" and "))


@cache
def locate(loc):
    if loc in coords:
        return coords[loc]
    elif loc in offsets:
        offsetfrom, offset = offsets[loc]
        return locate(offsetfrom) + offset
    elif loc in midpts:
        a, b = midpts[loc]
        return (locate(a) + locate(b)) // 2
    raise KeyError(f"{loc} not found!")


print(locate("SHOVEL"))
