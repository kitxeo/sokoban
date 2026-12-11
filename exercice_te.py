# with open("inventory.txt", "r", encoding="utf-8") as file:
#     #1. tout en une seule fois
#     content = file.read()
#     #utiliser split

#     # 2. ligne par ligne dans une boucle
#     for line in file:
#         print(repr(line))
#     #utiliser strip pour 2-3

#     #3. toutes les lignes dans une liste
#     lines = file.readlines()
#     # stocke chaque ligne dans une liste
#     # chaque ligne lue garde son \n

# print(content)

# line = "  #..T#\n"
# line.strip()
# line.restrip()

# content.split("\n")
# content.splitlines()

# # quand le fichier n'existe pas,
# # il faut faire un try / except

def load_quest(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            quest = [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        print("Error: file not found")
    return quest

print(load_quest("quest.txt"))

def save_quests(quest, path):
    pass