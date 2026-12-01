from pathlib import Path
import sys

def main():
    puzzle = Path(sys.argv[1]).read_text().strip().split("\n")
    counts = dict()
    for id in puzzle:
        counts[id] = counts.get(id, 0) + 1
    sorted_counts = sorted(list(counts.items()), reverse=True, key=lambda x : x[1])
    (id1, id2, id3) = [int(id) for (id, count) in sorted_counts[:3]]
    print(id1 * id2 * id3)


if __name__ == "__main__":
    main()
