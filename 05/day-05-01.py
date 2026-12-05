import sys
from pathlib import Path
import re
import functools
import itertools

re_append = re.compile(r"\[([0-9])\]")
re_multiply = re.compile(r"\[\*([0-9])\]")
re_divide = re.compile(r"\[\/([0-9])\]")
re_replace = re.compile(r"\[([0-9])->([0-9])\]")
re_octal = re.compile(r"\[oct\]")
re_backspace = re.compile(r"\[bksp\]")

def append(append_value: int, num: int) -> int:
    if num == 0:
        return append_value
    return num * 10 + append_value

def multiply(multiply_value: int, num: int) -> int:
    return num * multiply_value

def divide(divide_value: int, num: int) -> int:
    return num // divide_value

def replace(from_value: int, to_value: int, num: int) -> int:
    return int(str(num).replace(str(from_value), str(to_value)))

def octal(num: int) -> int:
    return int(oct(num)[2:])

def backspace(num: int) -> int:
    return num // 10

operations = [
    (re_append, append),
    (re_multiply, multiply),
    (re_divide, divide),
    (re_replace, replace),
    (re_octal, octal),
    (re_backspace, backspace),
]

def get_button(identifier: str) -> functools.partial:
    for (regex, func) in operations:
        if not (m := regex.match(identifier)):
            continue
        groups = [int(capture) for capture in m.groups()]
        return functools.partial(func, *groups)
    assert False # Shouldn't happen

def apply_button_sequence(seq) -> int:
    result = 0
    for button in seq:
        result = button(result)
    return result

def get_button_sequences(buttons):
    result = []
    for i in range(3):
        result += list(itertools.product(buttons, repeat=(i+1)))
    return result

def main():
    puzzle = Path(sys.argv[1]).read_text().strip().split(" ")
    buttons = [get_button(identifier) for identifier in puzzle]
    button_sequences = get_button_sequences(buttons)
    possible_values = {0}
    for seq in button_sequences:
        possible_values.add(apply_button_sequence(seq))
    solution = sum(possible_values)
    print(solution)

if __name__ == "__main__":
    main()
