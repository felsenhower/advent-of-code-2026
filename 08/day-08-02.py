from pathlib import Path
import sys
from tqdm import tqdm

# this is dumb lol

def str_rev(s: str) -> str:
    return "".join(reversed(s))

def main():
    puzzle = [line.strip().split(" ")[-1] for line in Path(sys.argv[1]).read_text().strip().splitlines()]
    seed = puzzle[0]
    pw_start = int(puzzle[1]) + 100000000000000
    pw_len = int(puzzle[2])
    pw_end = pw_start + pw_len
    extended_seed = seed
    step = 1
    with tqdm(total=pw_end) as pbar:
        while len(extended_seed) < pw_end:
            extended_seed = extended_seed + str_rev(extended_seed[(step-1):(2*step-1)])
            step += 1
            if step % 1000 == 0:
                pbar.n = len(extended_seed)
                pbar.set_description(f"{step=}")
                pbar.refresh()
        password = extended_seed[(pw_start-1):(pw_end-1)]
        assert len(password) == pw_len
        print(password)

if __name__ == "__main__":
    main()
