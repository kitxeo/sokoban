"""
------------------------------------
            PYXEL IMPORT
------------------------------------
"""
import pyxel
import time
import curses
from pyparsing import col

"""
------------------------------------
            KEY + MOVE
------------------------------------
"""

class App():
    def __init__(self):

    def update(self): # keybinds

    def draw(self):
# KEYBINDS
# if level_one_check == False or pyxel.btnp(pyxel.KEY_R):
    # reset the level
def keybinds():
    def update(self): # keybinds
        if pyxel.btn(pyxel.KEY_UP):
            self.player.move_up() # move player up
        elif pyxel.btn(pyxel.KEY_DOWN):
            self.player.move_down() # move player down
        elif pyxel.btn(pyxel.KEY_RIGHT):
            self.player.move_right() # move player right
        elif pyxel.btn(pyxel.KEY_LEFT):
            self.player.move_left() # move player left
        if pyxel.btnp(pyxel.KEY_ESC):
            pyxel.quit()
        # save the current location of the player in the grid


"""
------------------------------------
            TILE / DRAW
------------------------------------
"""
# while True:
#     read_keyboard()
#     update_state()
#     draw_frame()
player = "@"
barreel = "$"

level_one = [
    ["#", "#", "#", "#", "#\n"],
    ["#", " ", player, ".", "#\n"],
    ["#", "*", " ", " ", "#\n"],
    ["#", " ", " ", "$", "#\n"],
    ["#", " ", " ", " ", "#\n"],
    ["#", "#", "#", "#", "#\n"]
]


def update():
    pass # steps 1 and 2

def draw(): # step 3
    for i in range(6):
        print(level_one[i])
        i += 1
    print(input(keybinds()))
# pyxel.init(128, 128, title="SOKOBAN by Kitxeo")
# pyxel.run(update, draw)
draw()
