from itertools import product

from rich import print

from util import readtext

buttons = [btn.replace("[", "").replace("]", "") for btn in readtext().strip().split(" ")]

print(buttons)


def evaluate(val, btn):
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


final_vals = {}
for seq in product(buttons, repeat=3):
    val = 0
    for btn in seq:
        val = evaluate(val, btn)
    final_vals[val] = seq

print(final_vals)
print(sum(final_vals))
