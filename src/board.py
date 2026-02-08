import constants
import piece as p
import random



class Board:
    def __init__(self):
        self.board = [[0 for _ in range(constants.PLAY_AREA_RATIO[0])] for _ in range(constants.PLAY_AREA_RATIO[1])]
        self.piece = None
        self.add_piece_to_board(random.choice(list(constants.BLOCKS.keys())))


    def get(self):
        return self.board

    def print_board(self):
        for row in self.board:
            print(row)

    # def step():
    #     for y in range(constants.PLAY_AREA_RATIO[1]):
    #         for x in range(constants.PLAY_AREA_RATIO[0]):

    def draw(self, pygame, screen):
        for y in range(constants.PLAY_AREA_RATIO[1]):
            for x in range(constants.PLAY_AREA_RATIO[0]):
                if self.board[y][x] != 2:
                    pygame.draw.rect(
                        screen,
                        "white",
                        pygame.Rect(
                            constants.PLAY_AREA_LOCATION[0] + x * constants.BLOCK_SIZE[0],
                            constants.PLAY_AREA_LOCATION[1] + y * constants.BLOCK_SIZE[1],
                            constants.BLOCK_SIZE[0],
                            constants.BLOCK_SIZE[1],
                        ),
                    )
                        
                    pygame.draw.rect(
                        screen,
                        self.piece.color if self.board[y][x] == 1 else "black",
                        pygame.Rect(
                            constants.PLAY_AREA_LOCATION[0] + x * constants.BLOCK_SIZE[0],
                            constants.PLAY_AREA_LOCATION[1] + y * constants.BLOCK_SIZE[1],
                            constants.BLOCK_SIZE[0] - 2,
                            constants.BLOCK_SIZE[1] - 2,
                        ),
                    )

    # Move piece to given location, assumes location is valid
    def set_piece(self, location):
        self.erase_piece()

        self.piece.set_location(location)
        for y in range(len(self.piece.get_piece())):
            for x in range(len(self.piece.get_piece()[y])):
                if self.piece.get_piece()[y][x] != 0:
                    self.board[self.piece.get_location()[1]+y][self.piece.get_location()[0]+x] = 1

    def erase_piece(self):
        for y in range(len(self.piece.get_piece())):
            for x in range(len(self.piece.get_piece()[y])):
                if self.piece.get_piece()[y][x] != 0 and self.board[self.piece.get_location()[1]+y][self.piece.get_location()[0]+x] != 2:
                    self.board[self.piece.get_location()[1]+y][self.piece.get_location()[0]+x] = 0

    # Rotates the piece and moves it left or right if the rotation would cause it to go out of bounds
    def rotate_piece(self):
        rotated = self.piece.rotate()
        left_kick = 0
        right_kick = 0
        if self.piece.get_location()[0] < 0:
            left_kick = -self.piece.get_location()[0]
        elif self.piece.get_location()[0]+len(rotated[0]) > constants.PLAY_AREA_RATIO[0]:
            right_kick = self.piece.get_location()[0]+len(rotated[0]) - constants.PLAY_AREA_RATIO[0]

        print(f"LEFT KICK: {left_kick} RIGHT KICK: {right_kick}")
            
        if self.check_valid(rotated, (self.piece.get_location()[0]+left_kick-right_kick, self.piece.get_location()[1])):
            self.erase_piece()
            self.piece.set_piece(rotated)
            self.set_piece((self.piece.get_location()[0]+left_kick-right_kick, self.piece.get_location()[1]))

    def move_left(self):
        if self.check_valid(self.piece.get_piece(), (self.piece.get_location()[0]-1, self.piece.get_location()[1])):
            self.set_piece((self.piece.get_location()[0]-1, self.piece.get_location()[1]))
        print(self.piece.get_location())

    def move_right(self):
        if self.check_valid(self.piece.get_piece(), (self.piece.get_location()[0]+1, self.piece.get_location()[1])):
            self.set_piece((self.piece.get_location()[0]+1, self.piece.get_location()[1]))

    def check_valid(self, piece, location):
        for y in range(len(piece)):
            for x in range(len(piece[y])):
                if piece[y][x] != 0:
                    if location[1]+y >= constants.PLAY_AREA_RATIO[1] or location[0]+x < 0 or location[0]+x >= constants.PLAY_AREA_RATIO[0] or self.board[location[1]+y][location[0]+x] == 2:
                        print("INVALID")
                        return False
        print("VALID")
        return True

    def add_piece_to_board(self, piece):
        self.piece = p.Piece(piece)
        location = self.piece.get_location()
        #self.piece.setLocation(location)

        for y in range(len(self.piece.get_piece())):
            for x in range(len(self.piece.get_piece()[y])):
                if self.piece.get_piece()[y][x] != 0:
                    self.board[location[1]+y][location[0]+x] = piece

    def step(self):
        if self.check_valid(self.piece.get_piece(), (self.piece.get_location()[0], self.piece.get_location()[1]+1)):
            self.set_piece((self.piece.get_location()[0], self.piece.get_location()[1]+1))
        else:
            for y in range(len(self.piece.get_piece())):
                for x in range(len(self.piece.get_piece()[y])):
                    if self.piece.get_piece()[y][x] != 0:
                        self.board[self.piece.get_location()[1]+y][self.piece.get_location()[0]+x] = 2
            self.clear_lines()
            self.add_piece_to_board(random.choice(list(constants.BLOCKS.keys())))

    def clear_lines(self):
        for i in range(len(self.board)):
            if 0 not in self.board[i]:
                del self.board[i]
                self.board.insert(0, [0 for _ in range(constants.PLAY_AREA_RATIO[0])])