"""
Script Name : main.py
Description : Day 1 - Dusty Shed
Author      : @tonybnya
"""

from collections import Counter


def read_input(input_file: str) -> list[int]:
    ids: list[int] = []
    with open(input_file, "r", encoding="utf-8") as file:
        for line in file:
            ids.append(int(line.strip()))
    return ids


def get_top_ids(x: int, ids: list[int]) -> list[int]:
    return [id for id, _ in Counter(ids).most_common(x)]


def get_least_ids(x: int, ids: list[int]) -> list[int]:
    return [id for id, _ in Counter(ids).most_common()[: -x - 1 : -1]]


def cal_prod(top_ids: list[int]) -> int:
    prod: int = 1
    for id in top_ids:
        prod *= id
    return prod


if __name__ == "__main__":
    input_file: str = "input.txt"

    x: int = 3

    ids: list[int] = read_input(input_file)

    top_ids: list[int] = get_top_ids(x, ids)
    prod_top: int = cal_prod(top_ids)

    least_ids: list[int] = get_least_ids(x, ids)
    prod_least: int = cal_prod(least_ids)

    print(ids)
    print(top_ids)
    print(least_ids)
    print(prod_top)
    print(prod_least)
