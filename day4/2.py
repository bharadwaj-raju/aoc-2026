from util import readtext

barcodes = [readtext().replace("\n", "")]


instrs_needed = []

for barcode in barcodes:
    instr_len = 0
    for instr_len in range(1, len(barcode) + 1):
        possible = True
        substitutions = {}
        for i in range(instr_len, len(barcode)):
            # print(f"  barcode pos {i}")
            src = barcode[i % instr_len]
            dst = barcode[i]
            can_be_filled = False
            if dst == "?":
                # print("    dst is ?")
                can_be_filled = True
            elif src == dst:
                # print(f"    src == dst == {src}")
                can_be_filled = True
            elif src == "?":
                if (i % instr_len) in substitutions:
                    if substitutions[i % instr_len] == dst:
                        can_be_filled = True
                else:
                    can_be_filled = True
                    substitutions[i % instr_len] = dst

            if not can_be_filled:
                possible = False
                break
        if possible:
            break
    print(barcode, instr_len, substitutions)
    instrs_needed.append(instr_len)

print(sum(instrs_needed))
