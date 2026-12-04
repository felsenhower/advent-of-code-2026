from pathlib import Path
import sys
from enum import StrEnum

class Color(StrEnum):
    RED = 'r'
    ORANGE = 'o'
    YELLOW = 'y'
    GREEN = 'g'
    BLUE = 'b'
    VIOLET = 'v'

def matches_char_at(barcode: list[Color|None], sublength: int, i: int) -> bool:
    remembered_color = None
    for j, color in enumerate(barcode):
        if j % sublength != i:
            continue
        if color == None:
            continue
        if remembered_color is None:
            remembered_color = color
            continue
        if color != remembered_color:
            return False
    return True

def matches_sublength(barcode: list[Color | None], sublength: int) -> bool:
    for i in range(sublength):
        if not matches_char_at(barcode, sublength, i):
            return False
    return True

def min_length(barcode: list[Color | None]) -> int:
    length = len(barcode)
    for sublength in range(1, length):
        if matches_sublength(barcode, sublength):
            return sublength
    return length

def get_color(s: str) -> Color | None:
    try:
        return Color(s)
    except ValueError:
        return None

def main():
    lines = Path(sys.argv[1]).read_text().splitlines()
    puzzle = [[get_color(c) for c in line.strip()] for line in lines]
    result = 0
    for barcode in puzzle:
        result += min_length(barcode)
    print(result)

if __name__ == "__main__":
    main()
