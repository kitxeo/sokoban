"""
------------------------------------
            PYXEL IMPORT
------------------------------------
"""
import pyxel
from pyparsing import col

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

def draw(self): #idk why you need it
    pass

class App(): # whole clas of the ap
    game_over = False
    # the stuff to import the txt map   
    with open("sokoban_lev1.txt", "r", encoding="utf-8") as file:
            levels = file.read()

    blocks = levels.split("\n\n\n")
    print(len(blocks))

    map = blocks[0].splitlines()
    for i in range(len(map)):
        print(map[i], " ")
        i += 1
    #detect if still in the map
    def is_in_grid(grid, row, col):
        if row < 0 or row >= len(grid):
            return False
        if col < 0 or col >= len(grid[row]):
            return False
        return True

    #find .... something
    positions = []
    def find(grid, value):
        for row in range(len(grid)):
            for col in range(len(grid[row])):
                    if grid[row][col] == value:
                        positions.append([row, col])
        return positions

    def place_player(grid, row, col, length):
        for i in range(length):
            grid[row][col + i] = "@"
    #check if the game is over or not
    while game_over == False:
        key_input = print(input(keybinds()))

        def horizontal_move(): #okay this doesnt wokr at all
            def count_neighbors(grid, row, col, value):
                total = 0
                for name in DIRECTIONS:
                    dy, dx = DIRECTIONS[name]
                    r = row + dy
                    c = col + dx
                    if is_in_grid(grid, r, c):
                        if grid[r][c] == value:
                            total = total + 1
                return total

            count_neighbors(map, 2, 2, "#$.") # 1
         # should be func but didnt had the time
        horizontal_move = dx
        vertical_move = dy
        row = []
       
        # same as below
        DIRECTIONS = {
         "up": (dy, dx),
         "down": (dy, dx),
         "left": (dy, dx),
         "right": (dy, dx),
        }
        # wip

        #should calculate directions but idk how
        dy, dx = DIRECTIONS["up"]
        neighbor = (row + dy, col + dx)

        # when input tick a new frame

        if key_input == pyxel.KEY_UP:
            find_player = find(map, "@")
            #calculate the position of neighbors of the map
            # supprress player in current frame
            # calculate new coordinates
            is_in_grid(map, horizontal_move(), vertical_move()) #verify the borders arent crossed, ye like trump
            place_player(map, find_player, horizontal_move()) #place again the player
    if game_over == True:
        print("game over")

App() #call the wholefun
# [
#     ["~", "~", "B"],
#     ["~", "~", "B"],
#     ["~", "~", "~"],
# ]

# row = ["~", "~", "B", "B", "~"]

# print(row[2])       # B : lit la case
# row[1] = "B"        # change la valeur de la case
# print(len(row))     # 5 : ajoute le nombre d'élément
# row.append("~")     # ajoute à la fin
# row.pop()           # supprime le dernier élément

# row[10]
# # OUTPUT: IndexError: list index out of range => l'index n'existe pas

# # 2. Parcourir une liste : valeur != position
# # Par valeur
# for cell in row:
#     print(cell, end=" ")
# # OUTPUT: ~ ~ ~ B B ~

# # Par indice
# for i in range(len(row)):
#     if row[i] == "B":
#         print("Boat at ", i)

# # OUTPUT: Boat at 2
# # Boat at 3

# # 3. Le = ne copie pas une liste
# a = ["~", "~", "~"]
# b = a
# b[0] = 'B'

# print(a)
# # OUTPUT: ['b', '~', '~'] <- a change aussi
# c = a.copy()
# c[1] = "B"
# print(a)
# # OUTPUT: ['B', '~', '~'] <- a change pas

# # 4. Une liste peut contenir des listes
# sea = [
#     ["~", "~", "B"],
#     ["~", "~", "B"],
#     ["~", "~", "~"],
# ]

# sea[0]      # ['~', '~', 'B'] : une ligne
# sea[0][2]   # 'B' : une case
# len(sea)    # 3 : nombre de lignes
# len(sea[0]) # 3 : nombre de cases par ligne

# # EXERCICE

# """"
# ------------------------------------
#         GÉNÉRER DES GRILLES
# ------------------------------------
# """
# # 1. Générer une grille avec deux boucles
# def create_grid(nb_rows, nb_cols, value):
#     grid = []
#     for row in range(nb_rows):
#         line = []
#         for col in range(nb_cols):
#             line.append(line)
#         grid.append(line)
#     return grid
# sea = create_grid(5, 5, "~")

# # 2. Générer une grille depuis un texte
# text = "~~B\n~~B\n~~~"

# lines = text.split("\n")
# # OUTPUT: ['~~B',
# #          '~~B',
# #          '~~~']

# grid = []
# for line in lines:
#     grid.append(list(line))

# # OUTPUT: [['~', '~', 'B'],
# #          ['~', '~', 'B'],
# #          ['~', '~', ~']]

# # 3. Placer des éléments dans une grille
# def place_ship(grid, row, col, length):
#     for i in range(length):
#         grid[row][col + i] = "B"

# sea = create_grid(5, 5, "~")
# place_ship(sea, 1, 1, 3)

# # 4. Placer des éléments dans une grille
# def print_grid(grid):
#     header = "   "
#     for col in range(len(grid[a])):
#         header = header + str(col)
#     print(header)
#     for row in range(len(grid)):
#         print(str(row) + "  " + " ".join(grid[row]))

# print_grid(sea)

# # EXERCICE

# """ ------------------------------------ """

# """
# ------------------------------------
#     SE REPÉRER DANS UNE GRILLES
# ------------------------------------
# """

# # 1. Ligne et colonne, y et x
# grid[row][col]
# grid[2][3]

# height = len(grid)
# width = len(grid[0])
# # OUTPUT: 4
# # > 5

# # 2. Rester dans la grille
# def is_in_grid(grid, row, col):
#     if row < 0 or row >= len(grid):
#         return False
#     if col < 0 or col >= len(grid[row]):
#         return False
#     return True

# is_in_grid(sea, 0, 0)
# is_in_grid(sea, 5, 0)
# is_in_grid(sea, -1, 2)

# # OUTPUT: True
# # > False: too low
# # > False: too high

# # 3. Position relatif des voisins
# DIRECTIONS = {
#     "up": (-1, 0),
#     "down": (1, 0),
#     "left": (0. -1),
#     "right": (0, 1),
# }

# dy, dx = DIRECTIONS["up"]
# neighbor = (row + dy, col + dx)

# # 4. Regarder les cases voisines
# def count_neighbors(grid, row, col, value):
#     total = 0
#     for name in DIRECTIONS:
#         dy, dx = DIRECTIONS[name]
#         r = row + dy
#         c = col + dx
#         if is_in_grid(grid, r, c):
#             if grid[r][c] == value:
#                 total = total + 1
#     return total

# count_neighbors(sea, 2, 2, "B") # 1

# # 5. Trouver où se trouve un élément
# def find(grid, value):
#     positions = []
#     for row in range(len(grid)):
#         for col in range(len(grid[row])):
#             if grid[row][col] == value:
#                 positions.append([row, col])
#     return positions

# find(sea, "B")
# # OUTPUT: [[1, 1], [1, 2], [1, 3]]

# # EXERCICE

# def shoot(grid, row, col):
#     print("out of grid")
#     print("hit !")
#     print("miss")
#     print("already shot")