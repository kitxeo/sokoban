"""
Se référer au HowTo - Développement de grille (B1)
------------------------------------
        COMPRENDRE LES LISTES
------------------------------------
"""
# 1. Une liste, ce sont des cases numérotées
row = ["~", "~", "B", "B", "~"]

print(row[2])       # B : lit la case
row[1] = "B"        # change la valeur de la case
print(len(row))     # 5 : ajoute le nombre d'élément
row.append("~")     # ajoute à la fin
row.pop()           # supprime le dernier élément

row[10]
# OUTPUT: IndexError: list index out of range => l'index n'existe pas

""" ------------------------------------ """

# 2. Parcourir une liste : valeur != position
# Par valeur
for cell in row:
    print(cell, end=" ")
# OUTPUT: ~ ~ ~ B B ~

# Par indice
for i in range(len(row)):
    if row[i] == "B":
        print("Boat at ", i)

# OUTPUT: Boat at 2
# Boat at 3

# 3. Le = ne copie pas une liste
a = ["~", "~", "~"]
b = a
b[0] = 'B'

print(a)
# OUTPUT: ['b', '~', '~'] <- a change aussi
c = a.copy()
c[1] = "B"
print(a)
# OUTPUT: ['B', '~', '~'] <- a change pas

# 4. Une liste peut contenir des listes
sea = [
    ["~", "~", "B"],
    ["~", "~", "B"],
    ["~", "~", "~"],
]

sea[0]      # ['~', '~', 'B'] : une ligne
sea[0][2]   # 'B' : une case
len(sea)    # 3 : nombre de lignes
len(sea[0]) # 3 : nombre de cases par ligne


# EXERCICE

""""
------------------------------------
        GÉNÉRER DES GRILLES
------------------------------------
"""
# 1. Générer une grille avec deux boucles
def create_grid(nb_rows, nb_cols, value):
    grid = []
    for row in range(nb_rows):
        line = []
        for col in range(nb_cols):
            line.append(line)
        grid.append(line)
    return grid
sea = create_grid(5, 5, "~")

# 2. Générer une grille depuis un texte
text = "~~B\n~~B\n~~~"

lines = text.split("\n")
# OUTPUT: ['~~B',
#          '~~B',
#          '~~~']

grid = []
for line in lines:
    grid.append(list(line))

# OUTPUT:[['~', '~', 'B'],
#         ['~', '~', 'B'],
#         ['~', '~', ~']]

# 3. Placer des éléments dans une grille
def place_ship(grid, row, col, length):
    for i in range(length):
        grid[row][col + i] = "B"

sea = create_grid(5, 5, "~")
place_ship(sea, 1, 1, 3)

# 4. Placer des éléments dans une grille
def print_grid(grid):
    header = "   "
    for col in range(len(grid[a])):
        header = header + str(col)
    print(header)
    for row in range(len(grid)):
        print(str(row) + "  " + " ".join(grid[row]))

print_grid(sea)

# EXERCICE

""" ------------------------------------ """

"""
------------------------------------
    SE REPÉRER DANS UNE GRILLES
------------------------------------
"""

# 1. Ligne et colonne, y et x
grid[row][col]
grid[2][3]

height = len(grid)      # 4
width = len(grid[0])    # 5

def is_in_grid(grid, row, col):
    if row < 0 or row >= len(grid):
        return False
    if col < 0 or col >= len(grid[row]):
        return False
    return True

is_in_grid(sea, 0, 0)
is_in_grid(sea, 5, 0)
is_in_grid(sea, -1, 2)

# OUTPUT: True
# False: too low
# False: too high

def shoot(grid, row, col):
    print("out of grid")
    print("hit !")
    print("miss")
    print("already shot")