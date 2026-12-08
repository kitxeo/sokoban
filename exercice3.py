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


"""
------------------------------------
        GÉNÉRER DES GRILLES
------------------------------------
"""

""" ------------------------------------ """

"""
------------------------------------
    SE REPÉRER DANS UNE GRILLES
------------------------------------
"""

def create_grid(nb_rows, nb_cols, value):
    grid = []
    for row in range(nb_rows):
        line = []
        for col in range(nb_cols):
            line.append(line)
        grid.append(line)
    return grid
sea = create_grid(5, 5 "~")

def shoot(grid, row, col):
    print("out of grid")
    print("hit !")
    print("miss")
    print("already shot")