from collections import defaultdict

from util import readlines

conn = defaultdict(list)
for line in readlines():
    src, dsts = line.split("-")
    for dst in dsts.split(","):
        conn[src].append(dst)
        conn[dst].append(src)


def degree(conn, x):
    return len(conn[x])


def unique_middle(conn):
    if len(conn) == 1:
        return next(iter(conn.keys()))
    has_four = [x for x in conn if degree(conn, x) == 4]
    if len(has_four) == 1:
        return has_four[0]
    return None


def remove_node(conn, x):
    nbs = conn[x]
    for nb in nbs:
        conn[nb].remove(x)
    del conn[x]


def remove_outer_edges(conn):
    edge = [x for x in conn if degree(conn, x) < 4]
    for x in edge:
        remove_node(conn, x)


while unique_middle(conn) is None:
    remove_outer_edges(conn)

print(unique_middle(conn))
