"""Advent of Code 2026 - Day 8."""


def step(input, n) -> str:
    extension = input[n - 1 : n + n - 1]
    return f"{input}{extension[::-1]}"


def part2() -> None:
    with open("inputs/day08.txt", "r", encoding="utf-8") as file:
        seed = ""
        start = 0
        length = 0
        for line in file.read().splitlines():
            if "Seed" in line:
                seed = line.split(": ")[1]
            if "start" in line:
                start = int(line.split(": ")[1])
                start += 100000000000000
            if "length" in line:
                length = int(line.split(": ")[1])

        i = 0
        while len(seed) < start + length:
            print(i)
            i += 1
            seed = step(seed, i)

        print(seed[start - 1 : start + length - 1])


def part1() -> None:
    with open("inputs/day08.txt", "r", encoding="utf-8") as file:
        seed = ""
        start = 0
        length = 0
        for line in file.read().splitlines():
            if "Seed" in line:
                seed = line.split(": ")[1]
            if "start" in line:
                start = int(line.split(": ")[1])
            if "length" in line:
                length = int(line.split(": ")[1])

        i = 0
        while len(seed) < start + length:
            i += 1
            seed = step(seed, i)

        print(seed[start - 1 : start + length - 1])


def main() -> None:
    part1()
    part2()


if __name__ == "__main__":
    main()
