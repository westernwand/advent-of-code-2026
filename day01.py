"""Advent of Code 2026 - Day 1."""


def main() -> None:
    # dict holding count of times each id appears
    id_count = {}
    with open("inputs/day01.txt", "r", encoding="utf-8") as file:
        for line in file:
            stripped = int(line.strip())
            if stripped in id_count:
                id_count[stripped] += 1
            else:
                id_count[stripped] = 1

    top_three_ids = dict(sorted(id_count.items(), key=lambda x: x[1], reverse=True)[:3])

    print(top_three_ids)
    top_mult = 1
    for id in top_three_ids:
        top_mult *= id
    print(top_mult)

    bottom_three_ids = dict(sorted(id_count.items(), key=lambda x: x[1])[:3])
    print(bottom_three_ids)
    bottom_mult = 1
    for id in bottom_three_ids:
        bottom_mult *= id
    print(bottom_mult)


if __name__ == "__main__":
    main()
