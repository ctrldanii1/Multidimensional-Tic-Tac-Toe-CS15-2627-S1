grid_1 = [
    ["X", "X", "X"],
    ["O", "O", "X"],
    ["O", "X", "O"]
]

grid_2 = [
    ["X", "O", "X"],
    ["X", "O", "O"],
    ["O", "O", "X"]
]

grid_3 = [
    ["X", "O", "O"],
    ["O", "X", "X"],
    ["O", "X", "X"]
]

grid_4 = [
    ["X", "O", "X"],
    ["X", "O", "O"],
    ["O", "X", "X"]
]

def display_grid(grid):
    for i in range(len(grid)):
        print(f" {grid[i][0]} | {grid[i][1]} | {grid[i][2]} ")
        if i < (len(grid)-1):
            print("---+---+---")


def check_rows(grid):
    for row in grid:
        if row[0] == row[1] == row[2] and row[0] != " ":
            return row[0]
    return None


def check_columns(grid):
    for col in range(3):
        if grid[0][col] == grid[1][col] == grid[2][col] and grid[0][col] != " ":
            return grid[0][col]
    return None
def check_diagonals(grid):
    if grid[0][0] == grid[1][1] == grid[2][2] and grid[0][0] != " ":
        return grid[0][0]
    if grid[0][2] == grid[1][1] == grid[2][0] and grid[0][2] != " ":
        return grid[0][2]
    return None


def determine_winner(grid):
    winner = check_rows(grid) or check_columns(grid) or check_diagonals(grid)
    if winner:
        return f"Winner: {winner}"
    is_full = True
    for row in grid:
        if " " in row:
            is_full = False
            break
    if is_full:
        return "Tie!"
    return "Game in progress"



grids = [grid_1, grid_2, grid_3, grid_4]

for i in range(len(grids)):
    print(f"\nGrid {i + 1}:")
    display_grid(grids[i])
    print(determine_winner(grids[i]))