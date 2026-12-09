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
level_one = [
    ["#", "#", "#", "#", "#"],
    ["#", " ", " ", " ", "#"],
    ["#", " ", " ", " ", "#"],
    ["#", " ", " ", " ", "#"],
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
# def move_player(): # keybinds
#     if pyxel.btnp(pyxel.KEY_UP):
#         # move player up
#     elif pyxel.btnp(pyxel.KEY_DOWN):
#         # move player down
#     elif pyxel.btnp(pyxel.KEY_RIGHT):
#         # move player right
#     elif pyxel.btnp(pyxel.KEY_LEFT):
#         # move player left
#     else:
#         # don't touch anything
#     # save the current location of the player in the grid

# #wip might have to remove??? to count if the player can play or if something is moving
# if turn == True:
#     move_player() # the player can move
#     turn = False
# else:
#     turn = True
