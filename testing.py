
def first_map():
    with open("sokoban_lev1.txt", "r", encoding="utf-8") as file:
        for line in file:
            print(repr(line))
first_map()
# first_map = blocks[0]
# print(first_map)