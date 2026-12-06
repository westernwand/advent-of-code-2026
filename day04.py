"""Advent of Code 2026 - Day 4."""


def try_length(n, barcode) -> bool:
    # can the barcode be represented with a instruction sequence of length n?
    for i in range(n):
        column = barcode[i::n].replace("?", "")  # slice then remove ? chars
        if len(set(column)) > 1:  # is there more than one char in that col?
            return False
    return True


def part1() -> None:
    instruction_count = 0
    with open("inputs/day04.txt", "r", encoding="utf-8") as file:
        barcodes = file.read().splitlines()
        for barcode in barcodes:
            for i in range(1, len(barcode) + 1):
                if try_length(i, barcode):
                    instruction_count += i
                    break

    print(instruction_count)


def part2() -> None:
    with open("inputs/day04.txt", "r", encoding="utf-8") as file:
        barcode = file.read().replace("\n", "")
        for i in range(1, len(barcode) + 1):
            if try_length(i, barcode):
                print(i)
                return


def main() -> None:
    part1()
    part2()


if __name__ == "__main__":
    main()
