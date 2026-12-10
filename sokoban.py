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
# while True:
#     read_keyboard()
#     update_state()
#     draw_frame()

level_one = [
    ["#", "#", "#", "#", "#"],
    ["#", " ", "@", ".", "#"],
    ["#", "*", " ", " ", "#"],
    ["#", " ", " ", "$", "#"],
    ["#", " ", " ", " ", "#"],
    ["#", "#", "#", "#", "#"]
]

TILE = 16
def draw_tiles(col, row):
    x = col * TILE
    y = row * TILE
    pyxel.rectb(x + 3,y + 3,16,16, pyxel.COLOR_YELLOW)

def update():
    pass # steps 1 and 2

def draw(): # step 3
    pyxel.cls(pyxel.COLOR_NAVY)
    pyxel.tilemap(0).pget(0, ['##########\n#       .#\n#   .#  $#\n#   $#  @#\n#        #\n##########'])
    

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


print(level_one)


"""
------------------------------------
            KEY + MOVE
------------------------------------
"""

# KEYBINDS
# if level_one_check == False or pyxel.btnp(pyxel.KEY_R):
    # reset the level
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
