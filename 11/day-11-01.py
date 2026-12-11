from pathlib import Path
import sys
import re
import functools

re_plus = re.compile(r"acc = acc \+ ([\-0-9]+)")
re_minus = re.compile(r"acc = ([\-0-9]+) \- acc")
re_greater = re.compile(r"acc > ([\-0-9]+)")
re_less = re.compile(r"acc < ([\-0-9]+)")

def greater(comp: int, acc: int) -> bool:
    return acc > comp

def less(comp: int, acc: int) -> bool:
    return acc < comp

def plus(summand: int, acc: int) -> int:
    return summand + acc

def minus(minuend: int, acc: int) -> int:
    return minuend - acc

def main():
    puzzle = [line.strip() for line in Path(sys.argv[1]).read_text().strip().splitlines()]
    instructions = []
    for line in puzzle:
        line = line.split(" if ")
        assert len(line) in (1,2)
        condition = None
        if len(line) == 2:
            if m := re_greater.match(line[1]):
                (comp,) = m.groups()
                comp = int(comp)
                condition = functools.partial(greater, comp)
            elif m := re_less.match(line[1]):
                (comp,) = m.groups()
                comp = int(comp)
                condition = functools.partial(less, comp)
            else:
                raise RuntimeError(f"Unexpected condition {line[1]}")
        else:
            condition = lambda value: True
        assert condition is not None
        instruction = None
        if m := re_plus.match(line[0]):
            (summand,) = m.groups()
            summand = int(summand)
            instruction = functools.partial(plus, summand)
        elif m := re_minus.match(line[0]):
            (minuend,) = m.groups()
            minuend = int(minuend)
            instruction = functools.partial(minus, minuend)
        else:
            raise RuntimeError(f"Unexpected instruction \"{line[0]}\"")
        assert instruction is not None
        instructions.append((condition, instruction))
        
    acc = 2026
    for (condition, instruction) in instructions:
        if condition(acc):
            acc = instruction(acc)
    print(acc)

if __name__ == "__main__":
    main()
