"""
------------------------------------
            PYXEL IMPORT
------------------------------------
"""

import pyxel

player = "@"
level_test = ["########", # the grid of the current level
              "#      #",
              "#      #",
              "#      #",
              "########"]
turn = True

"""
------------------------------------
                GRIDS
------------------------------------
"""



"""
------------------------------------
            KEY + MOVE
------------------------------------
"""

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
