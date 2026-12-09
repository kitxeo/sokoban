"""
------------------------------------
            PYXEL IMPORT
------------------------------------
"""
import pyxel
from pyparsing import col

"""
------------------------------------
            ////////////
------------------------------------
"""

player = "@"
level_test = ["########", # the grid of the current level
              "#      #",
              "#      #",
              "#      #",
              "########"]
turn = True
# WIP / NOT USABLE
"""
------------------------------------
                GRIDS
------------------------------------
"""
# MANDATORY VALUES
row = []
level_one = []
level_one_check = False

# GRID GENERATION
def create_grid(nb_rows, nb_cols, value):
    grid = []
    for row in range(nb_rows):
        line = []
        for col in range(nb_cols):
            line.append(value)
        grid.append(line)
    return grid
level_one = create_grid(9, 7, " ")

# WIP/ objects generation + position
def place_wall(grid, row, col, length):
    for i in range(length):
        grid[row][col + i] = "#"
place_wall(level_one, 6, 0, 4)

def place_floor(grid, row, col, length):
    for i in range(length):
        grid[row][col + i] = "#"
place_floor(level_one, 6, 0, 4)

def print_level_one(grid):
    header = "   "
    for col in range(len(grid[0])):
        header = header + str(col) + " "
    print(header)
    for row in range(len(grid)):
        print(str(row) + "  " + " ".join(grid[row]))

print_level_one(level_one)


"""
------------------------------------
            KEY + MOVE
------------------------------------
"""

# KEYBINDS
if level_one_check == False or pyxel.btnp(pyxel.KEY_R):
    # reset the level
def move_player(): # keybinds
    if pyxel.btnp(pyxel.KEY_UP):
        # move player up
    elif pyxel.btnp(pyxel.KEY_DOWN):
        # move player down
    elif pyxel.btnp(pyxel.KEY_RIGHT):
        # move player right
    elif pyxel.btnp(pyxel.KEY_LEFT):
        # move player left
    else:
        # don't touch anything
    # save the current location of the player in the grid

#wip might have to remove??? to count if the player can play or if something is moving
if turn == True:
    move_player() # the player can move
    turn = False
else:
    turn = True
