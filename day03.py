"""Advent of Code 2026 - Day 3."""


def dx_s(rest_of_row) -> list[int]:
    return [i + 1 for i, char in enumerate(rest_of_row) if char == "#"]


def dist_to_search(cur_x, cur_y, max_x, max_y) -> int:
    furthest_x = max_x - cur_x - 1
    furthest_y = max_y - cur_y - 1
    return min(furthest_y, furthest_x)


def part1() -> None:
    with open("inputs/day03.txt", "r", encoding="utf-8") as file:
        # convert file into addressable grid of # and .
        grid = [line.strip() for line in file]
        squares = 0
        for y in range(len(grid) - 1):
            for x in range(len(grid[y]) - 1):
                if grid[y][x] == "#":
                    potentials = dx_s(
                        grid[y][
                            x + 1 : x
                            + 1
                            + dist_to_search(x, y, len(grid[y]), len(grid))
                        ]
                    )  # could switch this to be more efficient by only doing one pass through each row
                    for potential in potentials:
                        if (
                            grid[y][x + potential] == "#"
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
