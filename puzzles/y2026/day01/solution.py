"""
Solution for 2026 day01

Summary goes here.
"""

import sys
from pathlib import Path

INPUT_FILE = Path.cwd() / "input.txt"


def load_inputs(input_file: Path) -> list[str]:
    """Load personal input file from local directory."""

    return input_file.read_text().splitlines()


def parse_input_data(data: list[str]) -> list[int]:
    """Convert each line from the inputs into a meaningful value."""

    return [int(line.strip()) for line in data if line.strip()]


def solve_part1() -> int:
    """Solve part one of the day01 puzzle."""

    input_data = parse_input_data(load_inputs(INPUT_FILE))

    unique_ids = set(input_data)
    id_counts = sorted(
        ((input_data.count(id_val), id_val) for id_val in unique_ids), reverse=True
    )
    top_id1, top_id2, top_id3 = id_counts[:3]
    return top_id1[1] * top_id2[1] * top_id3[1]


def solve_part2() -> int:
    """Solve part two of the day01 puzzle."""

    input_data = parse_input_data(load_inputs(INPUT_FILE))

    unique_ids = set(input_data)
    id_counts = sorted((input_data.count(id_val), id_val) for id_val in unique_ids)
    top_id1, top_id2, top_id3 = id_counts[:3]
    return top_id1[1] * top_id2[1] * top_id3[1]


if __name__ == "__main__":
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"{INPUT_FILE!s} does not exist! Please create one and paste in your puzzle inputs."
        )
    if len(sys.argv) > 1 and sys.argv[1] == "1":
        answer = solve_part1()
        print(f"Solution to part 1 = {answer}")
    if len(sys.argv) > 1 and sys.argv[1] == "2":
        answer = solve_part2()
        print(f"Solution to part 2 = {answer}")
