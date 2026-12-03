import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'common'))
from common import open_file, print_and_verify_answer, initialise_grid

def calculate_possible_squares(grid, row, col):
    max_row = len(grid)
    max_col = len(grid[0])
    possible_squares = []
    for size in range(2, min(max_row - row, max_col - col) + 1):
        possible_squares.append((row, col, row + size - 1, col + size - 1))
    return possible_squares

def are_all_corners_trees(grid, top_left_row, top_left_col, bottom_right_row, bottom_right_col):
    return (grid[top_left_row][top_left_col] == '#' and
            grid[top_left_row][bottom_right_col] == '#' and
            grid[bottom_right_row][top_left_col] == '#' and
            grid[bottom_right_row][bottom_right_col] == '#')

def run_part_one(mode, expected = None):
    grid_data = open_file( mode + ".txt")
    grid = initialise_grid(grid_data)
    max_row = len(grid)
    max_col = len(grid[0])
    squares_found = 0
    for row_idx in range(max_row):
        for col_idx in range(max_col):
            row = row_idx
            col = col_idx
            possible_squares = calculate_possible_squares(grid, row, col)
            for square in possible_squares:
                top_left_row, top_left_col, bottom_right_row, bottom_right_col = square
                if are_all_corners_trees(grid, top_left_row, top_left_col, bottom_right_row, bottom_right_col):
                    squares_found += 1

    print_and_verify_answer(mode, "one", squares_found, expected)

def run_part_two(mode, expected = None):
    grid_data = open_file( mode + ".txt")
    grid = initialise_grid(grid_data)
    print_and_verify_answer(mode, "two", None, expected)

# ADD EXPECTED OUTPUTS TO TESTS HERE 👇
run_part_one("test", 30)
run_part_one("prod", 264)
#run_part_two("test", 0)
# run_part_two("prod", 0)
# Now run it and watch the magic happen 🪄