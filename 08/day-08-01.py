from pathlib import Path
import sys

def str_rev(s: str) -> str:
    return "".join(reversed(s))

def main():
    puzzle = [line.strip().split(" ")[-1] for line in Path(sys.argv[1]).read_text().strip().splitlines()]
    seed = puzzle[0]
    pw_start = int(puzzle[1])
    pw_len = int(puzzle[2])
    pw_end = pw_start + pw_len
    extended_seed = seed
    step = 1
    while len(extended_seed) < pw_end:
        extended_seed = extended_seed + str_rev(extended_seed[(step-1):(2*step-1)])
        step += 1
    password = extended_seed[(pw_start-1):(pw_end-1)]
    assert len(password) == pw_len
    print(password)




if __name__ == "__main__":
    main()
