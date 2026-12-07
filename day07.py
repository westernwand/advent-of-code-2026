"""Advent of Code 2026 - Day 7."""


def process_coord(text) -> tuple[int, int]:
    x = 0
    y = 0
    coord = text.split(",")
    if coord[0][0] == "+":
        x = int(coord[0][1:])
    else:
        x = int(coord[0])
    if coord[1][0] == "+":
        y = int(coord[1][1:])
    else:
        y = int(coord[1])

    return (x, y)


def find_coords(location, locations) -> tuple[int, int]:
    descriptor = locations[location].split()
    if descriptor[0] == "at":
        return process_coord(descriptor[1])
    elif descriptor[0] == "between":
        x_a, y_a = find_coords(descriptor[1], locations)
        x_b, y_b = find_coords(descriptor[3], locations)
        return ((x_a + x_b) // 2, (y_a + y_b) // 2)
    else:
        # "from" in descriptor
        x_offset, y_offset = process_coord(descriptor[0])
        x_from, y_from = find_coords(descriptor[2], locations)
        return (x_from + x_offset, y_from + y_offset)


def part1() -> None:
    with open("inputs/day07.txt", "r", encoding="utf-8") as file:
        locations = {}
        for line in file.read().splitlines():
            split = line.split(" is ")
            locations[split[0]] = split[1]

        print(
            f"SHOVEL is at {find_coords('SHOVEL', locations)} ({locations['SHOVEL']})"
        )


def part2() -> None:
    pass


def main() -> None:
    part1()
    part2()


if __name__ == "__main__":
    main()
