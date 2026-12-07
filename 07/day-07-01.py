from pathlib import Path
import sys
from dataclasses import dataclass
import re
from functools import cache

@dataclass(unsafe_hash=True)
class At:
    abs_x: int
    abs_y: int

@dataclass(unsafe_hash=True)
class Rel:
    rel_x: int
    rel_y: int
    ref: str

@dataclass(unsafe_hash=True)
class Between:
    first: str
    second: str

re_at = re.compile(r"([A-Z]+) is at ([0-9]+),([0-9]+)")
re_rel = re.compile(r"([A-Z]+) is ([+\-0-9]+),([+\-0-9]+) from ([A-Z]+)")
re_between = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")

instructions = dict()

@cache
def get_pos_at(instruction):
    return (instruction.abs_x, instruction.abs_y)

@cache
def get_pos_rel(instruction):
    ref = instruction.ref
    (ref_x, ref_y) = get_pos(ref)
    rel_x = instruction.rel_x
    rel_y = instruction.rel_y
    return (ref_x + rel_x, ref_y + rel_y)

@cache
def get_pos_between(instruction):
    first = instruction.first
    second = instruction.second
    first_x, first_y = get_pos(first)
    second_x, second_y = get_pos(second)
    return ((first_x + second_x) // 2, (first_y + second_y) // 2)

@cache
def get_pos(name: str):
    instruction = instructions[name]
    if isinstance(instruction, At):
        return get_pos_at(instruction)
    elif isinstance(instruction, Rel):
        return get_pos_rel(instruction)
    elif isinstance(instruction, Between):
        return get_pos_between(instruction)
    else:
        raise RuntimeError(f'invalid instruction "{instruction}"')

def main():
    puzzle = Path(sys.argv[1]).read_text().strip().splitlines()
    global instructions
    for line in puzzle:
        line = line.strip()
        if m := re_at.match(line):
            name, abs_x, abs_y = m.groups()
            instructions[name] = At(abs_x=int(abs_x), abs_y=int(abs_y))
        elif m := re_rel.match(line):
            name, rel_x, rel_y, ref = m.groups()
            instructions[name] = Rel(rel_x=int(rel_x), rel_y=int(rel_y), ref=ref)
        elif m := re_between.match(line):
            name, first, second = m.groups()
            instructions[name] = Between(first=first, second=second)
        else:
            raise RuntimeError(f'Unable to parse "{line}"')
    x, y = get_pos("SHOVEL")
    print(f"{x},{y}")

if __name__ == "__main__":
    main()
