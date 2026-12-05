from functools import cache

from rich import print

from util import readtext

buttons = [btn.replace("[", "").replace("]", "") for btn in readtext().strip().split(" ")]

print(buttons)


def _evaluate(val, btn):
    if btn.startswith("*"):
        a = int(btn[1:])
        return val * a
    elif btn.startswith("/"):
        a = int(btn[1:])
        return val // a
    elif "->" in btn:
        a, b = btn.split("->")
        return int(str(val).replace(a, b))
    elif btn == "oct":
        return int(oct(val)[2:])
    elif btn == "bksp":
        return int(str(val)[:-1] or "0")
    else:
        return val * 10 + int(btn)


def evaluate(val, btn):
    e = _evaluate(val, btn)
    if e > 9999:
        return val
    return e


@cache
def reachable_from(val):
    return {val} | {evaluate(val, btn) for btn in buttons}


reachable = reachable_from(0)

while True:
    next_reachable = set()
    for r in reachable:
        next_reachable |= reachable_from(r)
    if len(next_reachable) == len(reachable):
        break
    reachable = next_reachable

print(sum(reachable))
