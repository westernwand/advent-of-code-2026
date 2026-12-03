"""Advent of Code 2026 - Day 2."""


def part1() -> None:
    waypoints = "roygbv"
    pos = "r"
    distance = 0

    with open("inputs/day02.txt", "r", encoding="utf-8") as file:
        instructions = file.readline().strip()
        for instruction in instructions:
            if pos == instruction:
                distance += 6
            else:
                while instruction != pos:
                    distance += 1
                    pos = waypoints[distance % len(waypoints)]

    print(f"Moved a total of {distance} steps on initial instructions")


def part2() -> None:
    waypoints = "roygbv"
    order = {"r": 0, "v": 1, "b": 2, "g": 3, "y": 4, "o": 5}
    pos = "r"
    distance = 0

    with open("inputs/day02.txt", "r", encoding="utf-8") as file:
        instructions_list = list(file.readline().strip())
        instructions_list.sort(key=lambda instruction: order[instruction])
        for instruction in instructions_list:
            if pos == instruction:
                distance += 6
            else:
                while instruction != pos:
                    distance += 1
                    pos = waypoints[distance % len(waypoints)]

    print(f"Moved a total of {distance} steps on sorted instructions")


def main() -> None:
    part1()
    part2()


if __name__ == "__main__":
    part1()
    part2()
