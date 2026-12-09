import pyxel

pyxel.init(128, 128, title="NDC 2023")

def update():
    if pyxel.btnp(pyxel.KEY_Q):
        pyxel.quit()

def draw():
    pyxel.cls(0)
    pyxel.rect(10, 10, 20, 20, 11)

pyxel.run(update, draw)

player = "@"
level_test = ["########", # the grid of the current level
              "#      #",
              "#      #",
              "#      #",
              "########"]
turn = True

input_key = input()

def move_player():
    if input_key == w:
        # move player up
    elif input_key == s:
        # move player down
    elif input_key == d:
        # move player right
    elif input_key == a:
        # move player left
    else:
        # don't touch anything
    # save the current location of the player in the grid

if turn == True:
    move_player() # the player can move
    turn = False
else:
    turn = True
