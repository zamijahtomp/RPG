WIN_WIDTH = 640
WIN_HEIGHT = 480
TILESIZE = 32 #every block that the character steps on, 32x32
FPS = 60 # update screen 60 frames per second

#Layers, player will be above the blocks
PLAYER_LAYER = 4
ENEMY_LAYER = 3
BLOCK_LAYER = 2
GROUND_LAYER = 1

PLAYER_SPEED = 3
ENEMY_SPEED = 2

#RGB: (Red, Green, Blue)
RED = (255, 0, 0) #color is represented by 256 bits
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 225, 0)
WHITE = (255, 255, 255)

tilemap = [
    'BBBBBBBBBBBBBBBBBBBBBBBBB',
    'B...E...................B',
    'B.......................B',
    'B....B..........B.......B',
    'B.......................B',
    'B........P..............B',
    'B...E...................B',
    'B.......................B',
    'B.......................B',
    'B.......................B',
    'B.......................B',
    'B....B..........B.......B',
    'B.......................B',
    'BBBBBBBBBBBBBBBBBBBBBBBBB',
    '.........................',
]