from collections import defaultdict
import sys

from z3 import Real, Solver, sat

from util import readlines, vec2

coords = {}
offsets = defaultdict(list)
inverse_offsets = {}
midpts = defaultdict(list)
inverse_midpts = defaultdict(list)

vars = {}
s = Solver()

for line in readlines():
    if "is at" in line:
        loc, coordstr = line.split(" is at ")
        coords[loc] = vec2(*map(int, coordstr.split(",")))

        loc_x, loc_y = Real(f"{loc}_x"), Real(f"{loc}_y")
        s.add(loc_x == coords[loc].x)
        s.add(loc_y == coords[loc].y)
        vars[loc] = (loc_x, loc_y)
    elif " from " in line:
        loc, _is, offsetstr, _from, offsetfrom = line.split(" ")
        offset = vec2(*map(int, offsetstr.split(",")))
        offsets[loc].append((offsetfrom, offset))
        offsets[offsetfrom].append((loc, offset))

        loc_x, loc_y = Real(f"{loc}_x"), Real(f"{loc}_y")
        offsetfrom_x, offsetfrom_y = Real(f"{offsetfrom}_x"), Real(f"{offsetfrom}_y")
        s.add(loc_x == offsetfrom_x + offset.x)
        s.add(loc_y == offsetfrom_y + offset.y)
        vars[loc] = (loc_x, loc_y)
        vars[offsetfrom] = (offsetfrom_x, offsetfrom_y)
    elif "is between" in line:
        loc, others = line.split(" is between ")
        midpts[loc].append(tuple(others.split(" and ")))
        oa, ob = others.split(" and ")
        inverse_midpts[oa].append((loc, ob))
        inverse_midpts[ob].append((loc, oa))

        loc_x, loc_y = Real(f"{loc}_x"), Real(f"{loc}_y")
        oa_x, oa_y = Real(f"{oa}_x"), Real(f"{oa}_y")
        ob_x, ob_y = Real(f"{ob}_x"), Real(f"{ob}_y")
        s.add(2 * loc_x == (oa_x + ob_x))
        s.add(2 * loc_y == (oa_y + ob_y))
        vars[loc] = (loc_x, loc_y)
        vars[oa] = (oa_x, oa_y)
        vars[ob] = (ob_x, ob_y)
    else:
        raise ValueError("parse error")


def is_mentioned_anywhere(loc):
    return loc in coords or loc in offsets or loc in midpts or loc in inverse_midpts


def locate(loc, _path=()):
    if not is_mentioned_anywhere(loc):
        print(" " * len(_path) + f"{loc} is NOT MENTIONED anywhere!")

    if loc in coords:
        print(" " * len(_path) + f"YES {loc} = {coords[loc]}")
        return coords[loc]

    # print(" " * len(_path) + f"locating {loc}\t[path={_path}]")

    if loc in _path:
        raise KeyError

    for a, b in midpts.get(loc, []):
        print(" " * len(_path) + f"{loc} = midpt({a}, {b})")
        try:
            pt = (locate(a, _path=_path + (loc,)) + locate(b, _path=_path + (loc,))) // 2
            print(" " * len(_path) + f"YES {loc} = {pt}")
            coords[loc] = pt
            return pt
        except KeyError:
            # print(" " * len(_path) + f"recursing on midpts ({a, b}) failed")
            pass

    for offsetfrom, offset in offsets.get(loc, []):
        print(" " * len(_path) + f"{loc} = {offsetfrom} + {offset}")
        try:
            pt = locate(offsetfrom, _path=_path + (loc,)) + offset
            print(" " * len(_path) + f"YES {loc} = {pt}")
            coords[loc] = pt
            return pt
        except KeyError:
            # print(" " * len(_path) + f"recursing on offset ({offsetfrom}) failed")
            pass

    for midpt, other in inverse_midpts.get(loc, []):
        print(" " * len(_path) + f"{loc} = {midpt} × 2 - {other}")
        try:
            pt = (locate(midpt, _path=_path + (loc,)) * 2) - locate(other, _path=_path + (loc,))
            print(" " * len(_path) + f"YES {loc} = {pt}")
            coords[loc] = pt
            return pt
        except KeyError:
            # print(" " * len(_path) + f"recursing on inverse midpts (midpt={midpt}, other={other}) failed")
            pass

    raise KeyError(f"{loc} not found!")


# print(len(coords))

# while "X" not in coords:
#     print(f"{len(coords)=} {len(offsets)=} {len(midpts)=} {len(inverse_midpts)=}")
#     for loc in offsets:
#         for offsetfrom, offset in offsets.get(loc, []):
#             if offsetfrom in coords:
#                 coords[loc] = coords[offsetfrom] + offset

#     for loc in midpts:
#         for oa, ob in midpts.get(loc, []):
#             if oa in coords and ob in coords:
#                 coords[loc] = (coords[oa] + coords[ob]) // 2

#     for loc in inverse_midpts:
#         for midpt, other in inverse_midpts.get(loc, []):
#             if midpt in coords and other in coords:
#                 coords[loc] = (coords[midpt] * 2) - coords[other]

# if len(sys.argv) > 2:
#     print(locate(sys.argv[2]))
# else:
#     print(locate("X"))
# print(locate("X"))

# should_try_again = True
# while should_try_again:
#     try:
#         locate("X")
#         should_try_again = False
#     except KeyError:
#         should_try_again = True

# print(locate("X"))
#

check = s.check()
print(check)
if check == sat:
    m = s.model()
    print(f"X = {m[vars['X'][0]]}, {m[vars['X'][1]]}")
