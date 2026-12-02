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

def get_waypoint():
    while True:
        for c in Waypoint:
            yield c

def main():
    program = [Waypoint(c) for c in Path(sys.argv[1]).read_text().strip()]
    waypoints = get_waypoint()
    pos = next(waypoints)
    result = 0
    for target_waypoint in program:
        while True:
            pos = next(waypoints)
            result += 1
            if pos == target_waypoint:
                break
    print(result)

if __name__ == "__main__":
    main()
