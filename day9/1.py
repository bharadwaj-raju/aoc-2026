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

CAN_CONNECT = {
    # North, South, East, West
    "#": 0b0000,
    "┌": 0b0110,
    "┘": 0b1001,
    "└": 0b1010,
    "┐": 0b0101,
    "─": 0b0011,
    "│": 0b1100,
}

board = readgrid(lines=readtext().translate(str.maketrans(BETTER_DISPLAYS)).splitlines())

display_grid(board)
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
            for d in goes_to(cell):
                nb_cell = grid_get(board, pos + d, "#")
                if blocked_for(nb_cell, d):
                    return False
    return True


def deduce(board):
    changes = 0

    for y, row in enumerate(board):
        for x, cell in enumerate(row):
            pos = vec2(x, y)
            n, e, s, w = (grid_get(board, pos + d, "#") for d in (COMPASS.N, COMPASS.E, COMPASS.S, COMPASS.W))
            if cell != ".":
                if COMPASS.S in goes_to(cell) and e != "." and COMPASS.S in goes_to(e):
                    two_down = pos + (COMPASS.S * 2)
                    two_down_e = pos + COMPASS.E + (COMPASS.S * 2)
                    if blocked_for(grid_get(board, two_down, "#"), COMPASS.S) and blocked_for(
                        grid_get(board, two_down_e, "#"), COMPASS.S
                    ):
                        print(f"!!!!!!!!!!!!!!!! {pos}")
                        grid_set(board, pos + COMPASS.S, "└")
                        grid_set(board, pos + COMPASS.E + COMPASS.S, "┘")
                continue

            obstructions = {nb - pos for nb in pos.cardinal_neighbors() if grid_get(board, nb, "#") == "#"}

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
