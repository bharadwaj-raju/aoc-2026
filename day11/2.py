from collections.abc import Sequence
from dataclasses import dataclass
from functools import cache

from util import inputkind, readlines

acc = 2026


@dataclass(frozen=True)
class Add:
    addend: int


@dataclass(frozen=True)
class SubFrom:
    minuend: int


@dataclass(frozen=True)
class IfGreater:
    comp: int
    then: Add | SubFrom


@dataclass(frozen=True)
class IfLesser:
    comp: int
    then: Add | SubFrom


type Instr = Add | SubFrom | IfGreater | IfLesser

instrs_list: list[Instr] = []


def parse_unconditional_instr(atoms):
    match atoms:
        case ["acc", "+", addend_str]:
            return Add(int(addend_str))
        case [minuend_str, "-", "acc"]:
            return SubFrom(int(minuend_str))
        case _:
            raise ValueError(f"{atoms} is not an unconditional instruction")


for line in readlines():
    line = line.replace("acc = ", "")
    match line.split():
        case [*head, "if", "acc", ">", gt_comp_str]:
            instrs_list.append(IfGreater(comp=int(gt_comp_str), then=parse_unconditional_instr(head)))
        case [*head, "if", "acc", "<", lt_comp_str]:
            instrs_list.append(IfLesser(comp=int(lt_comp_str), then=parse_unconditional_instr(head)))
        case other:
            instrs_list.append(parse_unconditional_instr(other))


instrs = tuple(instrs_list)


def propagate_forward(instrs: Sequence[Instr], acc: int) -> int:
    def apply_unconditional_instr(instr):
        nonlocal acc
        match instr:
            case Add(addend):
                acc += addend
            case SubFrom(minuend):
                acc = minuend - acc
            case _:
                raise ValueError(f"{instr} is not an unconditional instruction")

    for instr in instrs:
        match instr:
            case IfGreater(comp=comp, then=then):
                if acc > comp:
                    apply_unconditional_instr(then)
            case IfLesser(comp=comp, then=then):
                if acc < comp:
                    apply_unconditional_instr(then)
            case other:
                apply_unconditional_instr(other)

    return acc


# def propagate_back(instrs: Sequence[Instr], pos: int, acc: int):
#     if pos == -1:
#         if propagate_forward(instrs, acc) == 2026:
#             yield acc
#         return

#     def apply_unconditional_inverse(instr: Instr, acc: int):
#         match instr:
#             case Add(addend):
#                 return acc - addend
#             case SubFrom(minuend):
#                 return minuend - acc
#             case _:
#                 raise ValueError(f"{instr} is not an unconditional instruction")

#     instr = instrs[pos]
#     # print(pos)
#     match instr:
#         case IfGreater(comp=_, then=then) | IfLesser(comp=_, then=then):
#             ifyes = apply_unconditional_inverse(then, acc)
#             ifnot = acc
#             # print(instrs[(pos):])
#             # print()
#             if propagate_forward(instrs[pos:], ifyes) == 2026:
#                 yield from propagate_back(instrs, pos - 1, ifyes)
#             if propagate_forward(instrs[pos:], ifnot) == 2026:
#                 yield from propagate_back(instrs, pos - 1, ifnot)
#         case other:
#             yield from propagate_back(instrs, pos - 1, apply_unconditional_inverse(other, acc))


def apply_unconditional_inverse(instr: Instr, acc: int):
    match instr:
        case Add(addend):
            return acc - addend
        case SubFrom(minuend):
            return minuend - acc
        case _:
            raise ValueError(f"{instr} is not an unconditional instruction")


# end-inclusive!
candidate_ranges = [(2026, 2026)]


def compress_ranges(ranges):
    out = []
    for s, e in sorted(ranges):
        if not out:
            out.append((s, e))
            continue
        if out[-1][1] >= s - 1:
            out[-1] = (out[-1][0], max(e, out[-1][1]))
            continue
        out.append((s, e))
    return sorted(out)


DEBUGGING = True


def range_valid(r):
    a, b = r
    return b >= a


pos = len(instrs) - 1
while pos != -1:
    print(len(instrs) - pos)
    # print(candidate_ranges)
    instr = instrs[pos]
    match instr:
        # consider some n' which is a candidate (i.e. we know it leads to 2026)
        # when we come to a conditional, what candidates could be produced?
        # n' will be a candidate iff is *false* on the condition
        # n = inverse(n') will be a candidate if n is *true* on the condition
        case IfGreater(comp=comp, then=then):
            next_candidate_ranges = []
            for start, end in candidate_ranges:
                inv_start = apply_unconditional_inverse(then, start)
                inv_end = apply_unconditional_inverse(then, end)

                inv_start, inv_end = sorted([inv_start, inv_end])

                if inv_start > comp and inv_end > comp:
                    next_candidate_ranges.append((inv_start, inv_end))
                    # if not range_valid(next_candidate_ranges[-1]):
                    # raise ValueError(f"invs>c inve>c {(inv_start, inv_end)}")

                elif inv_start > comp:
                    raise ValueError("I guess I need to figure this out")
                elif inv_end > comp:
                    next_candidate_ranges.append((comp + 1, inv_end))
                    # if not range_valid(next_candidate_ranges[-1]):
                    # raise ValueError(f"inve>c invs<=c {(comp + 1, inv_end)}")

                if start <= comp and end <= comp:
                    next_candidate_ranges.append((start, end))
                    # if not range_valid(next_candidate_ranges[-1]):
                    # raise ValueError(f"s<=c e<=c {(start, end)}")
                elif start <= comp:
                    next_candidate_ranges.append((start, comp))
                    # if not range_valid(next_candidate_ranges[-1]):
                    # raise ValueError(f"s<=c {(start, comp)}")

            # if DEBUGGING and inputkind() == "small":
            #     true_next_candidate_ranges = []
            #     for start, end in candidate_ranges:
            #         for x in range(start, end + 1):
            #             inv = apply_unconditional_inverse(then, x)
            #             if inv > comp:
            #                 true_next_candidate_ranges.append((inv, inv))
            #             if x <= comp:
            #                 true_next_candidate_ranges.append((x, x))
            #     if compress_ranges(true_next_candidate_ranges) != compress_ranges(next_candidate_ranges):
            #         DEBUGGING = False
            #         import IPython

            #         IPython.embed(colors="neutral")

        case IfLesser(comp=comp, then=then):
            next_candidate_ranges = []
            for start, end in candidate_ranges:
                inv_start = apply_unconditional_inverse(then, start)
                inv_end = apply_unconditional_inverse(then, end)
                inv_start, inv_end = sorted([inv_start, inv_end])

                # if inv_start < comp:
                #     ...
                #     # next_candidate_ranges.append((inv_start, comp - 1))
                #     # if not range_valid(next_candidate_ranges[-1]):
                #     # raise ValueError(f"invs<c {(inv_start, comp - 1)}")
                if inv_end < comp:
                    next_candidate_ranges.append((inv_start, inv_end))
                    # if not range_valid(next_candidate_ranges[-1]):
                    #     raise ValueError(f"inve<c {(inv_start, inv_end)}")
                elif inv_start < comp:
                    next_candidate_ranges.append((inv_start, comp - 1))

                if start >= comp:
                    next_candidate_ranges.append((start, end))
                    # if not range_valid(next_candidate_ranges[-1]):
                    #     raise ValueError(f"s>=c {(start, end)}")
                elif end >= comp:
                    next_candidate_ranges.append((comp, end))
                    # if not range_valid(next_candidate_ranges[-1]):
                    #     raise ValueError(f"e>=c {(comp, end)}")

            # if DEBUGGING and inputkind() == "small":
            #     true_next_candidate_ranges = []
            #     for start, end in candidate_ranges:
            #         for x in range(start, end + 1):
            #             inv = apply_unconditional_inverse(then, x)
            #             if inv < comp:
            #                 true_next_candidate_ranges.append((inv, inv))
            #             if x >= comp:
            #                 true_next_candidate_ranges.append((x, x))
            #     if compress_ranges(true_next_candidate_ranges) != compress_ranges(next_candidate_ranges):
            #         import IPython

            #         IPython.embed(colors="neutral")

        case other:
            next_candidate_ranges = [
                tuple(sorted([apply_unconditional_inverse(other, start), apply_unconditional_inverse(other, end)]))
                for start, end in candidate_ranges
            ]
    candidate_ranges = compress_ranges(next_candidate_ranges)
    # candidates = {x for x in candidates if propagate_forward(instrs[pos:], x) == 2026}
    pos -= 1


# @cache
# def can_go_to_zero(instrs: Sequence[Instr], start_pos: int, cand: int) -> int:
#     if start_pos == -1:
#         return 1
#     instr = instrs[start_pos]
#     match instr:
#         case IfGreater(comp=comp, then=then):
#             inv = apply_unconditional_inverse(then, cand)
#             cands = set()
#             if inv > comp:
#                 cands.add(inv)
#             if cand <= comp:
#                 cands.add(cand)
#             return 2 + can_go_to_zero(instrs, start_pos - 1, cand)
#         case IfLesser(comp=comp, then=then):
#             inv = apply_unconditional_inverse(then, cand)
#             cands = set()
#             if inv < comp:
#                 cands.add(inv)
#             if cand >= comp:
#                 cands.add(cand)
#             return 2 + can_go_to_zero(instrs, start_pos - 1, cand)
#         case other:
#             return 1 + can_go_to_zero(instrs, start_pos - 1, apply_unconditional_inverse(other, cand))


# print(can_go_to_zero(instrs, len(instrs) - 1, 2026))


# print(candidate_ranges)
print(sum(e - s + 1 for s, e in candidate_ranges))


# try:
#     locations = set(propagate_back(instrs, len(instrs_list) - 1, 2026))
#     print(len(locations))
# except KeyboardInterrupt:
#     print("^C")
