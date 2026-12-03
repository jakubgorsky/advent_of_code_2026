#!/home/kubag/projects/advent_of_code_2026/.venv/bin/python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from vane.vane import *
from datetime import datetime

time_run = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
logfile_name = f"logs/{time_run}.log"

if not os.path.exists(logfile_name):
    os.makedirs("logs", exist_ok=True)
    with open(logfile_name, "w") as f:
        f.write(f"[INFO] STARTING LOG {time_run}")
        f.close()

Vane.init(None, True, "TRACE")

with open('input.txt') as f:
    grid = [list(line.strip()) for line in f]
    f.close()

# one square max

first = [["#",".",".",".","#"],
[".",".",".",".","."],
[".",".",".",".","."],
[".",".",".",".","."],
["#",".",".",".","#"]]

second = [[".","#",".",".","#"],
[".",".",".",".","."],
[".",".",".",".","."],
[".","#",".",".","#"],
[".",".",".",".","."]]

third = [[".",".",".",".","."],
[".",".",".",".","."],
[".","#","#",".","."],
[".","#","#",".","."],
[".",".",".",".","."]]

fourth = [["#",".","#","#","#"],
[".","#","#",".","#"],
["#","#",".","#","#"],
[".","#",".","#","."],
[".","#","#",".","#"]]

# two squares max

fifth = [["#",".",".","#"],
[".","#","#","."],
[".","#","#","."],
["#",".",".","#"]]

sixth = [["#",".",".",".","#"],
[".",".",".",".","."],
[".",".","#",".","#"],
[".",".",".",".","."],
["#",".","#",".","#"]]

seventh =[["#",".",".",".","#",".","."],
[".",".",".",".",".",".","."],
[".",".","#",".",".",".","#"],
[".",".",".",".",".",".","."],
["#",".",".",".","#",".","."],
[".",".",".",".",".",".","."],
[".",".","#",".",".",".","#"]]

eight = [[".","#","#",".","."],
[".","#","#",".","#"],
[".",".",".",".","."],
["#",".","#","#","."],
[".",".","#","#","."]]

# five squares

ninth = [
["#",".","#",".","#"],
[".",".",".",".","."],
["#",".","#",".","#"],
[".",".",".",".","."],
["#",".","#",".","#"]]

# thirty squares

tenth = [["#","#","#","#","#"],
["#","#","#","#","#"],
["#","#","#","#","#"],
["#","#","#","#","#"],
["#","#","#","#","#"]]

# six suqares

eleventh = [[".",".","#",".",".",".","."],
[".",".",".",".","#",".","."],
[".","#",".",".",".",".","#"],
[".",".",".","#",".",".","."],
["#",".",".",".",".","#","."],
[".",".","#",".",".",".","."],
[".",".",".",".","#",".","."]]

twelve = [["#","#","#","#","#","#","#"],
["#","#","#","#","#","#","#"],
["#","#","#","#","#","#","#"],
["#","#","#","#","#","#","#"],
["#","#","#","#","#","#","#"],
["#","#","#","#","#","#","#"],
["#","#","#","#","#","#","#"]]

def print_current_pos(msg, array, x, y):
    array_str = ""
    for i in range(len(array)):
        for j in range(len(array[i])):
            if i == x and j == y:
                array_str += f"[{array[i][j]}]"
            else:
                array_str += f" {array[i][j]} "
        array_str += "\n"
    note(f"{msg}\n{array_str}")

def check_corner(char, tree):
    return char == tree

def is_square(array_to_check, row, col, s, tree, LOGLEVEL="TRACE"):
    Vane.set_loglevel(LOGLEVEL.upper())
    debug(f"Checking square at ({row},{col}) with size {s}...")
    if not check_corner(array_to_check[row][col], tree):
        warn(f"Top-left corner ({row},{col}) is not a tree")
        return False

    info(f"Top-left corner ({row},{col}) is a tree, proceeding...")
    debug(f"Checking bottom corner ({row+s},{col+s})...")
    if not check_corner(array_to_check[row+s][col+s], tree):
        warn(f"Bottom-right corner ({row+s},{col+s}) is not a tree")
        # print_current_pos("Bottom-right corner check:", array_to_check, row+s, col+s)
        return False

    info(f"Bottom-right corner ({row+s},{col+s}) is a tree")
    debug(f"Checking bottom-left corner ({row+s},{col})...")
    if not check_corner(array_to_check[row+s][col], tree):
        warn(f"Bottom-left corner ({row+s},{col}) is not a tree")
        # print_current_pos("Bottom-left corner check:", array_to_check, row+s, col)
        return False

    info(f"Bottom-left corner ({row+s},{col}) is a tree")
    debug(f"Checking top-right corner ({row},{col+s})...")
    if not check_corner(array_to_check[row][col+s], tree):
        warn(f"Top-right corner ({row},{col+s}) is not a tree")
        # print_current_pos("Top-right corner check:", array_to_check, row, col+s)
        error(f"Tree not found.")
        return False
    info(f"Top-right corner ({row},{col+s}) is a tree")
    info(f"Square found at ({row},{col}) with size {s}")
    return True

no_squares = 0
tree = "#"
array_to_check = grid

# for row in range(len(array_to_check)):
#     debug(f"Checking row {row}...")
#     for col in range(len(array_to_check[row])):
#         curr_max_h = len(array_to_check) - row
#         curr_max_w = len(array_to_check[row]) - col

#         s = min(curr_max_h - 1, curr_max_w - 1)

#         if s <= 0:
#             continue
#         for i in range(1, s + 1):
#             if is_square(array_to_check, row, col, i, tree, LOGLEVEL="error"):
#                 no_squares += 1
#     log("")

from itertools import combinations

trees = []

trees = {
    (r,c)
    for r, row in enumerate(array_to_check)
    for c, cell in enumerate(row)
    if cell == tree
}

info(f"Grid dimensions: {len(array_to_check)} x {len(array_to_check[0])}")
info(f"Trees found: {len(trees)}")

squares = set()

def check_vector(a, b):
    dx = b[0] - a[0]
    dy = b[1] - a[1]
    mid_x = (a[0] + b[0]) / 2
    mid_y = (a[1] + b[1]) / 2
    debug(f"Vector from {a} to {b}: ({dx}, {dy})")
    debug(f"Midpoint: ({mid_x}, {mid_y})")
    rot_v = (-dy, dx)
    debug(f"Rotated vector: ({rot_v[0]}, {rot_v[1]})")
    p1 = (mid_x + rot_v[0] / 2, mid_y + rot_v[1] / 2)
    p2 = (mid_x - rot_v[0] / 2, mid_y - rot_v[1] / 2)
    if p1[0] < 0 or p1[1] < 0:
        warn("P1 has negative components")
        return None
    if p2[0] < 0 or p2[1] < 0:
        warn("P2 has negative components")
        return None
    if not p1[0].is_integer() or not p1[1].is_integer():
        warn("P1 has non-integer components")
        return None
    if not p2[0].is_integer() or not p2[1].is_integer():
        warn("P2 has non-integer components")
        return None
    return ((int(p1[0]), int(p1[1])), (int(p2[0]), int(p2[1])))


def bound_check(array, point):
    r, c = point
    if r < 0 or c < 0:
        return False
    if r >= len(array) or c >= len(array[0]):
        return False
    return True


def tree_check(array, point):
    r, c = point
    if 0 <= r < len(array) and 0 <= c < len(array[0]):
        return array[r][c] == "#"
    return False

import time

start = time.time()

for a, b in combinations(trees, 2):
    debug(str(a) + ", " + str(b))
    points = check_vector(a, b)
    if points is None:
        continue
    p1, p2 = points
    if not tree_check(array_to_check, p1):
        continue
    if not tree_check(array_to_check, p2):
        continue
    square = frozenset((a, b, p1, p2))
    if square not in squares:
        squares.add(square)
        no_squares += 1

end = time.time()

print(f"Total squares found: {no_squares}")
print(f"Runtime: {end - start} seconds")

