from itertools import combinations

from util import grid_set, readgrid, readtext, vec2, grid_get, display_grid, COMPASS

BETTER_DISPLAYS = {
    "F": "┌",
    "J": "┘",
    "L": "└",
    "7": "┐",
    "-": "─",
    "|": "│",
}

BASE_PRINTING_RATES = {
    BETTER_DISPLAYS["|"]: 2,
    BETTER_DISPLAYS["-"]: 3,
    BETTER_DISPLAYS["F"]: 5,
    BETTER_DISPLAYS["7"]: 7,
    BETTER_DISPLAYS["L"]: 11,
    BETTER_DISPLAYS["J"]: 13,
}

CONNECTORS = {"┌", "┘", "└", "┐"}

N = COMPASS.N
S = COMPASS.S
E = COMPASS.E
W = COMPASS.W
INVER_DIRN = {N: "N", E: "E", W: "W", S: "S"}

GOES_TO = {
    # North, South, East, West
    "#": 0b0000,
    "┌": 0b0110,
    "┘": 0b1001,
    "└": 0b1010,
    "┐": 0b0101,
    "─": 0b0011,
    "│": 0b1100,
}

GOES_TO_DIRNS = {
    cell: set(dirn for i, dirn in enumerate((W, E, S, N)) if GOES_TO[cell] & (1 << i)) for cell in GOES_TO
}
assert set(GOES_TO_DIRNS["┐"]) == {S, W}

COMES_FROM = {
    # North, South, East, West
    "#": 0b0000,
    "┌": 0b1001,
    "┘": 0b0110,
    "└": 0b0101,
    "┐": 0b1010,
    "─": 0b0011,
    "│": 0b1100,
}

COMES_FROM_DIRNS = {
    cell: set(dirn for i, dirn in enumerate((W, E, S, N)) if COMES_FROM[cell] & (1 << i)) for cell in COMES_FROM
}

board = readgrid(lines=readtext().translate(str.maketrans(BETTER_DISPLAYS)).splitlines())

# display_grid(board)
print("*")


def resolve_connector(n, e, s, w):
    conn_n = n in ("│", "┌", "┐")
    conn_e = e in ("─", "┐", "┘")
    conn_s = s in ("│", "└", "┘")
    conn_w = w in ("─", "┌", "└")

    connections = (conn_n, conn_e, conn_s, conn_w)

    if connections == (True, False, True, False):
        return "│"
    elif connections == (False, True, False, True):
        return "─"
    elif connections == (False, True, True, False):
        return "┌"
    elif connections == (False, False, True, True):
        return "┐"
    elif connections == (True, True, False, False):
        return "└"
    elif connections == (True, False, False, True):
        return "┘"
    else:
        return None


def blocked_for(cell, direction):
    return {
        "┌": {
            COMPASS.N: False,
            COMPASS.W: False,
        },
        "┘": {
            COMPASS.S: False,
            COMPASS.E: False,
        },
        "└": {
            COMPASS.S: False,
            COMPASS.W: False,
        },
        "┐": {
            COMPASS.E: False,
            COMPASS.N: False,
        },
        "─": {
            COMPASS.E: False,
            COMPASS.W: False,
        },
        "│": {
            COMPASS.N: False,
            COMPASS.S: False,
        },
        "#": {},
        ".": {
            COMPASS.N: False,
            COMPASS.S: False,
            COMPASS.E: False,
            COMPASS.W: False,
        },
    }[cell].get(direction, True)


def goes_to(cell):
    return {
        "┌": {
            -COMPASS.N,
            -COMPASS.W,
        },
        "┘": {
            -COMPASS.S,
            -COMPASS.E,
        },
        "└": {
            -COMPASS.S,
            -COMPASS.W,
        },
        "┐": {
            -COMPASS.E,
            -COMPASS.N,
        },
        "─": {
            -COMPASS.E,
            -COMPASS.W,
        },
        "│": {
            -COMPASS.N,
            -COMPASS.S,
        },
        "#": {},
    }[cell]


def valid(board):
    for y, row in enumerate(board):
        for x, cell in enumerate(row):
            pos = vec2(x, y)
            if cell in "#.":
                continue
            for dirn in GOES_TO_DIRNS[cell]:
                nb = pos + dirn
                nb_cell = grid_get(board, nb, "#")
                if nb_cell == ".":
                    continue
                if (GOES_TO[cell] & COMES_FROM[nb_cell]) == 0:
                    print(f"blocked!! {pos}={cell} {nb}={nb_cell} {INVER_DIRN[dirn]}")
                    return False

    return True


def deduce(board):
    changes = 0

    for y, row in enumerate(board):
        for x, cell in enumerate(row):
            pos = vec2(x, y)
            n, e, s, w = (grid_get(board, pos + d, "#") for d in (COMPASS.N, COMPASS.E, COMPASS.S, COMPASS.W))
            if cell != ".":
                continue

            obstructions = set()
            for d in (N, S, E, W):
                nb = pos + d
                nb_cell = grid_get(board, nb, "#")
                if nb_cell == ".":
                    continue
                if d not in COMES_FROM_DIRNS[nb_cell]:
                    obstructions.add(d)

            # need_connections = set()
            # for d1, d2 in combinations((N, S, E, W), 2):
            #     nb1, nb2 = pos + d1, pos + d2
            #     nb1_cell, nb2_cell = grid_get(board, nb1, "#"), grid_get(board, nb2, "#")
            #     if "." in (nb1_cell, nb2_cell):
            #         continue
            #     if GOES_TO[nb1_cell] & COMES_FROM[nb2_cell]:
            #         need_connections.add((d1, d2))

            if obstructions == {COMPASS.N, COMPASS.W}:
                grid_set(board, pos, "┌")
                changes += 1
            elif obstructions == {COMPASS.N, COMPASS.E}:
                grid_set(board, pos, "┐")
                changes += 1
            elif obstructions == {COMPASS.S, COMPASS.W}:
                grid_set(board, pos, "└")
                changes += 1
            elif obstructions == {COMPASS.S, COMPASS.E}:
                grid_set(board, pos, "┘")
                changes += 1
            elif obstructions == {COMPASS.N, COMPASS.S}:
                grid_set(board, pos, "─")
                changes += 1
            elif obstructions == {COMPASS.E, COMPASS.W}:
                grid_set(board, pos, "│")
                changes += 1
            # else:
            #     for conn in map(set, need_connections):
            #         if conn in GOES_TO_DIRNS.values():
            #             grid_set(board, pos, next(x for x in GOES_TO_DIRNS if GOES_TO_DIRNS[x] == conn))
            #             changes += 1
            #             break

            # continue

            n, e, s, w = (grid_get(board, pos + d, "#") for d in (COMPASS.N, COMPASS.E, COMPASS.S, COMPASS.W))

            can_go = {
                COMPASS.N: n in ".┌┐│",
                COMPASS.S: s in ".└┘│",
                COMPASS.E: e in ".┘┐─",
                COMPASS.W: w in ".└┌─",
            }

            can_only_go = {
                COMPASS.N: n in "┌┐│",
                COMPASS.S: s in "└┘│",
                COMPASS.E: e in "┘┐─",
                COMPASS.W: w in "└┌─",
            }

            possible_changes = set()
            if can_only_go[COMPASS.N] and can_only_go[COMPASS.S]:
                possible_changes.add("│")
            if can_only_go[COMPASS.W] and can_only_go[COMPASS.E]:
                possible_changes.add("─")

            if n in "└┘─#":
                if (can_go[COMPASS.E]) ^ (can_go[COMPASS.W]):
                    possible_changes.add("┌" if can_go[COMPASS.E] else "┐")
            if s in "┌┐─#":
                if (can_go[COMPASS.E]) ^ (can_go[COMPASS.W]):
                    possible_changes.add("└" if can_go[COMPASS.E] else "┘")
            if e in "└┌│#":
                if (can_go[COMPASS.N]) ^ (can_go[COMPASS.S]):
                    possible_changes.add("┘" if can_go[COMPASS.N] else "┐")
            if w in "┘┐│#":
                if (can_go[COMPASS.N]) ^ (can_go[COMPASS.S]):
                    possible_changes.add("└" if can_go[COMPASS.N] else "┌")

            if rc := resolve_connector(n, e, s, w):
                possible_changes.add(rc)
            if len(possible_changes) == 1:
                grid_set(board, pos, possible_changes.pop())
                changes += 1
            elif possible_changes:
                print(pos, possible_changes)

            # oof

    return changes


def printing_cost(board):
    cost = 0
    for y, row in enumerate(board):
        for x, cell in enumerate(row):
            position_factor = 1 + y + 1000 * x
            cost += BASE_PRINTING_RATES.get(cell, 0) * position_factor
    return cost


while deduce(board):
    display_grid(board)
    print(valid(board))
    print("*")

print(printing_cost(board))
display_grid(board)
print(valid(board))
