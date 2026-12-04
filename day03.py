"""Advent of Code 2026 - Day 3."""


def dx_s(rest_of_row) -> list[int]:
    return [i + 1 for i, char in enumerate(rest_of_row) if char == "#"]


def part1() -> None:
    with open("inputs/day03.txt", "r", encoding="utf-8") as file:
        # convert file into addressable grid of # and .
        grid = [line.strip() for line in file]
        squares = 0
        for y in range(len(grid)):
            for x in range(len(grid[y])):
                if grid[y][x] == "#":
                    potentials = dx_s(
                        grid[y][x + 1 :]
                    )  # ideally do not search further right than remaining rows below us (e.g. if in second to last row, only need to search right by max 1 square)
                    # also could switch this to be more efficient by only doing one pass through each row
                    for potential in potentials:
                        if (
                            grid[y][x + potential] == "#"
                            and y + potential
                            < len(
                                grid
                            )  # inefficient solution to stop array out of bounds
                            and grid[y + potential][x] == "#"
                            and grid[y + potential][x + potential] == "#"
                        ):
                            squares += 1

    print(f"{squares} squares found")


def part2() -> None:
    pass


def main() -> None:
    part1()
    part2()


if __name__ == "__main__":
    main()
