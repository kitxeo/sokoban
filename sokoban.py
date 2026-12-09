"""
------------------------------------
            PYXEL IMPORT
------------------------------------
"""
import pyxel
from pyparsing import col

"""
------------------------------------
            TILE / DRAW
------------------------------------
"""
while True:
    read_keyboard()
    update_state()
    draw_frame()

TILE = 16
def draw_tiles(col, row):
    x = col * TILE
    y = row * TILE
    pyxel.rectb(x + 0,y + 0,16,16, pyxel.COLOR_YELLOW)
    pyxel.rectb(x + 0,y + 0,16,16, pyxel.COLOR_YELLOW)
def update():
    pass # steps 1 and 2

def draw(): # step 3
    pyxel.cls(pyxel.COLOR_NAVY)
    draw_tiles(1, 1)
    draw_tiles(1, 2)
    draw_tiles(2, 1)
    draw_tiles(2, 2)
    draw_tiles(3, 1)
    draw_tiles(3, 3)
    draw_tiles(4, 1)

pyxel.init(128, 128, title="SOKOBAN by Kitxeo")
pyxel.run(update, draw)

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
level_one = [
    ["#", "#", "#", "#", "#"],
    ["#", " ", "@", ".", "#"],
    ["#", "*", " ", " ", "#"],
    ["#", " ", " ", "$", "#"],
    ["#", " ", " ", " ", "#"],
    ["#", "#", "#", "#", "#"]
]

print(level_one)


"""
------------------------------------
            KEY + MOVE
------------------------------------
"""

# # KEYBINDS
# if level_one_check == False or pyxel.btnp(pyxel.KEY_R):
#     # reset the level
# def keybinds(): # keybinds
#     if pyxel.btn(pyxel.KEY_UP):
#         # move player up
#     elif pyxel.btn(pyxel.KEY_DOWN):
#         # move player down
#     elif pyxel.btn(pyxel.KEY_RIGHT):
#         # move player right
#     elif pyxel.btn(pyxel.KEY_LEFT):
#         # move player left
#     elif pyxel.btnp(pyxel.KEY_ESC):
#         # if in game: quit to menu
            # else: quit to desk
#     else:
#         pass # don't touch anything
#     # save the current location of the player in the grid

# #wip might have to remove??? to count if the player can play or if something is moving
# if turn == True:
#     move_player() # the player can move
#     turn = False
# else:
#     turn = True
