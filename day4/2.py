from util import readtext

barcodes = [readtext().replace("\n", "")]


instrs_needed = []

for barcode in barcodes:
    for instr_len in range(1, len(barcode) + 1):
        possible = True
        substitutions = {}
        for i in range(instr_len, len(barcode)):
            srci = i % instr_len
            src = barcode[srci]
            dst = barcode[i]
            can_be_filled = False
            if dst == "?":
                can_be_filled = True
            elif src == dst:
                can_be_filled = True
            elif src == "?":
                if srci in substitutions:
                    if substitutions[srci] == dst:
                        can_be_filled = True
                else:
                    can_be_filled = True
                    substitutions[srci] = dst

            if not can_be_filled:
                possible = False
                break
        if possible:
            print(barcode, instr_len, substitutions)
            instrs_needed.append(instr_len)
            break

print(sum(instrs_needed))
