"""Advent of Code 2026 - Day 5."""


def noop(value) -> int:
    return value


def append(value, a) -> int:
    if value == 0 or int(str(value) + str(a)) > 9999:
        return a
    return int(str(value) + str(a))


def multiply(value, a) -> int:
    if value * a > 9999:
        return a
    return value * a


def divide(value, a) -> int:
    return value // a


def replace(value, a, b) -> int:
    return int(str(value).replace(str(a), str(b)))


def oct(value) -> int:
    if value == 0:
        return 0

    quotient = value
    octal = ""

    while quotient != 0:
        quotient, remainder = divmod(quotient, 8)
        octal = str(remainder) + octal

    if int(octal) > 9999:
        return value
    return int(octal)


def backspace(value) -> int:
    if len(str(value)) == 1:
        return 0
    return int(str(value)[:-1])


def process_instruction_set(instruction_set, value=0) -> int:
    for instruction in instruction_set:
        if instruction == "[noop]":
            value = noop(value)
        elif instruction == "[oct]":
            value = oct(value)
        elif instruction == "[bksp]":
            value = backspace(value)
        elif instruction[1] == "/":
            value = divide(value, int(instruction[2]))
        elif instruction[1] == "*":
            value = multiply(value, int(instruction[2]))
        elif instruction[2] == "-":
            value = replace(value, int(instruction[1]), int(instruction[4]))
        else:
            value = append(value, int(instruction[1]))

    return value


def part1() -> None:
    reachable_numbers = []
    with open("inputs/day05.txt", "r", encoding="utf-8") as file:
        button_texts = file.readline().strip().split(" ")
        button_texts.append("[noop]")

        instruction_sets = []
        for i in range(len(button_texts)):
            for j in range(len(button_texts)):
                for k in range(len(button_texts)):
                    instruction_sets.append(
                        [button_texts[i], button_texts[j], button_texts[k]]
                    )

        for instruction_set in instruction_sets:
            result = process_instruction_set(instruction_set)
            if result not in reachable_numbers:
                reachable_numbers.append(result)

    print(
        f"The sum of all reachable numbers in 3 button presses or less is {sum(reachable_numbers)}"
    )


def part2() -> None:
    reachable_numbers = []
    queue = [0]
    with open("inputs/day05.txt", "r", encoding="utf-8") as file:
        button_texts = file.readline().strip().split(" ")
        while len(queue) > 0:
            number = queue.pop()
            for button_text in button_texts:
                result = process_instruction_set([button_text], number)
                if result not in reachable_numbers:
                    queue.append(result)
                    reachable_numbers.append(result)

    print(f"The sum of all reachable numbers under 10,000 is {sum(reachable_numbers)}")


def main() -> None:
    part1()
    part2()


if __name__ == "__main__":
    main()
