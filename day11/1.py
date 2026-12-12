from util import readlines

acc = 2026

for line in readlines():
    if "if" in line:
        line += " else acc"
    exec(line)

print(acc)
