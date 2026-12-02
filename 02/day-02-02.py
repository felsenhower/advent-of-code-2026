from enum import StrEnum
import sys
from pathlib import Path

class Waypoint(StrEnum):
    RED = 'r'
    ORANGE = 'o'
    YELLOW = 'y'
    GREEN = 'g'
    BLUE = 'b'
    VIOLET = 'v'

def distance(pos: Waypoint, target: Waypoint):
    s = [w for w in Waypoint] * 2
    i = s.index(pos)
    s = s[i+1:]
    i = s.index(target)
    return i + 1

def get_farthest_waypoint(pos, inventory):
    # Try short-circuit
    if inventory[pos] > 0:
        return pos
    return max(((w, distance(pos, w)) for (w, c) in inventory.items() if c > 0), key=lambda x: x[1])[0]

def main():
    original_program = [Waypoint(c) for c in Path(sys.argv[1]).read_text().strip()]
    program_len = len(original_program)
    inventory = {w: original_program.count(w) for w in Waypoint}
    pos = Waypoint.RED
    result = 0
    for _ in range(program_len):
        w = get_farthest_waypoint(pos, inventory)
        result += distance(pos, w)
        pos = w
        inventory[w] = inventory[w] - 1
    print(result)

if __name__ == "__main__":
    main()
