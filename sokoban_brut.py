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
with open("sokoban_lev1.txt", "r", encoding="utf-8") as file:
        levels = file.readlines()

class App():
    score = 0

    def update(self): # for now idfk what its used for
        pass

    def __init__(self): # to initialize the game
        pyxel.init(50, 58, title="Sokoban de wish")
        pyxel.load("sokoban_resources.pyxres")
        self.score = 0
        self.draw()
        pyxel.run(self.update, self.draw)

    def draw(self):
        map = levels[self.score]
        self.wall = set()
        self.target = set()
        self.barrel = set()

        for y, i in enumerate(map):
            for x, j in enumerate(i):
                match x:
                    case "#":
                        self.wall.add((x,y))
                    case ".*+":
                        self.target.add((x,y))
                    case "$()":
                        self.barrels.add((x,y))
                    case "@+":
                        self.player = (x,y)
                    case _:
                        pass
    def keybinds(self): # keybinds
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

App()


#     TILE_SIZE = 0

#     """
# ------------------------------------
#             KEY + MOVE
# ------------------------------------
#     """

#     class Player():
#         def move_horizontally(self, dx):
#             tile_y = int(self.__y / TILE_SIZE)
#             tile_x = int(self.__x / TILE_SIZE)

#             new_x = self.__x + dx * self.DX

#             new_tile_x = tile_x + dx

#             if new_tile_x < 0 or new_tile_x >= self.world.WIDTH:
#                 return

#             # We always round "Down", so we can consider possible "up" and "bottom" tiles
#             next_tile_up = self.world.world_map[tile_y][new_tile_x]
#             next_tile_bottom = self.world.world_map[tile_y + 1][new_tile_x]

#             if (
#                 next_tile_up == item.WALL
#                 and collide(
#                     new_x, self.__y, new_tile_x * TILE_SIZE, tile_y * TILE_SIZE
#                 )
#             ) or (
#                 next_tile_bottom == item.WALL
#                 and collide(
#                     new_x, self.__y, new_tile_x * TILE_SIZE, (tile_y + 1) * TILE_SIZE
#                 )
#             ):
#                 self.pyxel_sounds.play_hit_wall_sound()
#                 return