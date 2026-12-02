"""
Script Name : main.py
Description : Day 2 - Fulminating Farmland
Author      : @tonybnya
"""

SEQUENCE: str = "roygbv"
CODES: dict = {"o": 1, "y": 2, "g": 3, "b": 4, "v": 5, "r": 6}
COLORS: dict = {1: "o", 2: "y", 3: "g", 4: "b", 5: "v", 6: "r"}


def rearrange_colors(program: str) -> str:
    codes: list[int] = []
    colors: list[str] = []
    for color in program:
        codes.append(CODES[color])
    for code in sorted(codes, reverse=True):
        colors.append(COLORS[code])
    return "".join(colors)


def read_input(input_file: str) -> str:
    with open(input_file, "r", encoding="utf-8") as file:
        return file.read().strip()


def follow_program(program: str) -> int:
    position: int = 0
    distance: int = 0

    for color in program:
        target = SEQUENCE.index(color)
        steps = (target - position) % len(SEQUENCE)

        if steps == 0:
            steps = len(SEQUENCE)

        distance += steps
        position = target

    return distance


if __name__ == "__main__":
    for input_file in (
        "sample0.txt",
        "sample1.txt",
        "sample2.txt",
        "sample3.txt",
        "input.txt",
    ):
        program: str = read_input(input_file)
        print(f"{program} -> {follow_program(program)}")

    for prog in ("rybryb", "vrvbvg", "groovyyoyo", "roygbvroygbvroygbv"):
        program = rearrange_colors(prog)
        print(f"{program} -> {follow_program(program)}")

    input_file: str = "input.txt"
    prog: str = read_input(input_file)
    program: str = rearrange_colors(prog)
    print(f"{program} -> {follow_program(program)}")
