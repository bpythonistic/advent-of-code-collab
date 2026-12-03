"""
Solution for 2026 day02

Summary goes here.
"""

import sys
from collections.abc import Generator
from pathlib import Path

INPUT_FILE = Path.cwd() / "input.txt"
WAYPOINT_KEY = "roybgv"


def load_waypoints(input_file: Path) -> Generator[int]:
    """Load waypoints from the input file."""

    data = input_file.read_text().strip()

    for c in data:
        yield WAYPOINT_KEY.index(c)


def calc_distance(wp: int, last_wp: int = 0) -> int:
    """Calculate the distance between two waypoints."""

    return wp - last_wp if wp > last_wp else wp - last_wp + len(WAYPOINT_KEY)


def next_distance(data: list[int], init_wp: int = 0) -> Generator[int]:
    """Calculate the next distance between waypoints."""

    last_wp = init_wp
    for wp in data:
        yield calc_distance(wp, last_wp=last_wp)
        last_wp = wp


def sorted_waypoints(input_file: Path, init_wp: int = 0) -> list[int]:
    """Sort waypoints by distance from the initial waypoint."""

    return sorted(
        (calc_distance(wp, last_wp=init_wp) for wp in load_waypoints(input_file)),
        reverse=True,
    )


def solve_part1() -> int:
    """Solve part one of the day02 puzzle."""

    data = list(load_waypoints(INPUT_FILE))
    return sum(next_distance(data))


def solve_part2() -> int:
    """Solve part two of the day02 puzzle."""

    return sum(next_distance(sorted_waypoints(INPUT_FILE)))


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
