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
