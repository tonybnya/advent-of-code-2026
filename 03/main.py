"""
Script Name : main.py
Description : Day 3 - Foggy Forest
Author      : @tonybnya
"""


def read_input(input_file: str) -> list[list[str]]:
    map: list[list[str]] = []
    with open(input_file, "r", encoding="utf-8") as file:
        for line in file:
            map.append(list(line.strip()))
    return map


def count_squares(grid: list[list[str]]) -> int:
    """Count grid-aligned squares whose four corner cells are trees ('#')."""
    if not grid:
        return 0

    rows, cols = len(grid), len(grid[0])
    count = 0

    # Treat each cell as the top-left corner.
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != "#":
                continue

            # Try each possible side length.
            max_side = min(rows - 1 - r, cols - 1 - c)
            for side in range(1, max_side + 1):
                if (
                    grid[r][c + side] == "#"
                    and grid[r + side][c] == "#"
                    and grid[r + side][c + side] == "#"
                ):
                    count += 1

    return count


def count_squares_rotated(grid: list[list[str]]) -> int:
    """Count squares of any orientation whose four corners are '#' cells."""
    if not grid:
        return 0

    rows, cols = len(grid), len(grid[0])
    trees = [(r, c) for r in range(rows) for c in range(cols) if grid[r][c] == "#"]

    diagonal_count = 0

    for i, (r1, c1) in enumerate(trees):
        for r2, c2 in trees[i + 1 :]:
            dr = r2 - r1
            dc = c2 - c1

            # The remaining corners must have integer grid coordinates.
            if (dr + dc) % 2 or (dr - dc) % 2:
                continue

            # Rotate the diagonal vector by 90 degrees around its midpoint.
            r3 = (r1 + r2 - dc) // 2
            c3 = (c1 + c2 + dr) // 2
            r4 = (r1 + r2 + dc) // 2
            c4 = (c1 + c2 - dr) // 2

            if (
                0 <= r3 < rows
                and 0 <= c3 < cols
                and 0 <= r4 < rows
                and 0 <= c4 < cols
                and grid[r3][c3] == "#"
                and grid[r4][c4] == "#"
            ):
                diagonal_count += 1

    return diagonal_count // 2


if __name__ == "__main__":
    files: list[str] = [
        "sample0.txt",  # 1 square
        "sample1.txt",  # 1 square
        "sample2.txt",  # 1 square
        "sample3.txt",  # 1 square
        "sample4.txt",  # 2 squares
        "sample5.txt",  # 2 squares
        "sample6.txt",  # 2 squares
        "sample7.txt",  # 2 squares
        "sample8.txt",  # 5 squares
        "sample9.txt",  # 30 squares
        "input.txt",  # ? squares
    ]
    for input_file in files:
        map: list[list[str]] = read_input(input_file)
        # print(count_squares(map))
        # print("---")
        print(count_squares_rotated(map))
