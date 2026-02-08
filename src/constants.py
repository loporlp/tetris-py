

WINDOW_SIZE = (720,1280)

# Play area constants
PLAY_AREA_RATIO = (10,20)
PLAY_AREA_SCALE = 55
PLAY_AREA_SIZE = (PLAY_AREA_RATIO[0]*PLAY_AREA_SCALE, PLAY_AREA_RATIO[1]*PLAY_AREA_SCALE)
PLAY_AREA_LOCATION = ((WINDOW_SIZE[0]-PLAY_AREA_SIZE[0])//2, WINDOW_SIZE[1]-PLAY_AREA_SIZE[1]-50)

# Block constants
BLOCK_SIZE = (PLAY_AREA_SCALE, PLAY_AREA_SCALE)
BLOCKS = {
    "HERO": (
        [[0, 0, 0, 0],
         [1, 1, 1, 1],
         [0, 0, 0, 0],
         [0, 0, 0, 0]],
        "blue"
    ),

    "ORANGE_RICKY": (
        [[0, 0, 1],
         [1, 1, 1],
         [0, 0, 0]],
        "orange"
    ),

    "BLUE_RICKY": (
        [[1, 0, 0],
         [1, 1, 1],
         [0, 0, 0]],
        "blue"
    ),

    "CLEVELAND_Z": (
        [[1, 1, 0],
         [0, 1, 1],
         [0, 0, 0]],
        "red"
    ),

    "RHODE_ISLAND_Z": (
        [[0, 1, 1],
         [1, 1, 0],
         [0, 0, 0]],
        "red"
    ),

    "TEEWEE": (
        [[0, 1, 0],
         [1, 1, 1],
         [0, 0, 0]],
        "purple"
    ),

    "SMASHBOY": (
        [[1, 1],
         [1, 1]],
        "yellow"
    )
}

# OLD BLOCKS
# BLOCKS = {
#     "HERO": (
#         [[0, 0, 0, 0],
#          [1, 1, 1, 1],
#          [0, 0, 0, 0],
#          [0, 0, 0, 0]],
#         "blue"
#     ),

#     "ORANGE_RICKY": (
#         [[0, 0, 0, 1],
#          [0, 1, 1, 1],
#          [0, 0, 0, 0],
#          [0, 0, 0, 0]],
#         "orange"
#     ),

#     "BLUE_RICKY": (
#         [[1, 0, 0, 0],
#          [1, 1, 1, 0],
#          [0, 0, 0, 0],
#          [0, 0, 0, 0]],
#         "blue"
#     ),

#     "CLEVELAND_Z": (
#         [[0, 1, 1, 0],
#          [0, 0, 1, 1],
#          [0, 0, 0, 0],
#          [0, 0, 0, 0]],
#         "red"
#     ),

#     "RHODE_ISLAND_Z": (
#         [[0, 1, 1, 0],
#          [0, 0, 1, 1],
#          [0, 0, 0, 0],
#          [0, 0, 0, 0]],
#         "orange"
#     ),

#     "TEEWEE": (
#         [[0, 1, 0, 0],
#          [1, 1, 1, 0],
#          [0, 0, 0, 0],
#          [0, 0, 0, 0]],
#         "purple"
#     ),

#         "TEEWEE": (
#         [[0, 1, 0],
#          [1, 1, 1],
#          [0, 0, 0]],
#         "purple"
#     ),

#     "SMASHBOY": (
#         [[0, 1, 1, 0],
#          [0, 1, 1, 0],
#          [0, 0, 0, 0],
#          [0, 0, 0, 0]],
#         "yellow"
#     ),

#     "TEST": (
#         [[1, 1, 1, 1],
#          [1, 0, 1, 1],
#          [1, 1, 1, 1],
#          [1, 1, 1, 1]],
#         "PINK"
#     )
# }