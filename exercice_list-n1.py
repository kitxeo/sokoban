from pyparsing import col


row = ["~", "~", "B", "B", "~"]

# print(row[2])       # B : lit la case
# row[1] = "B"        # change la valeur de la case
# print(len(row))     # 5 : ajoute le nombre d'élément
row.append("~")     # ajoute à la fin
row.pop()           # supprime le dernier élément

row[2]

for cell in row: # remove the list signs
    print(cell, end=" ")

def count(row, value):
    for i in range(len(row)):
        value += 1
        print("value = ", value)

count(row, 0)

def firstIndex(row, value):
    i = 0
    for j in row:
        if j == value:
            print(i)
        i += 1
    return
firstIndex(row, 0)