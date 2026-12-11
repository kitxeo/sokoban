from pyparsing import col

row = []
sea = []

def create_grid(nb_rows, nb_cols, value):
    grid = []
    for row in range(nb_rows):
        line = []
        for col in range(nb_cols):
            line.append(value)
        grid.append(line)
    return grid
sea = create_grid(9, 7, "~")

def place_ship(grid, row, col, length):
    for i in range(length):
        grid[row][col + i] = "B"
place_ship(sea, 6, 0, 4)

def print_grid(grid):
    header = "   "
    for col in range(len(grid[0])):
        header = header + str(col) + " "
    print(header)
    for row in range(len(grid)):
        print(str(row) + "  " + " ".join(grid[row]))

print_grid(sea)
