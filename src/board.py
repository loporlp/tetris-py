import constants
import piece as p



class Board:
    def __init__(self):
        self.board = [[0 for _ in range(constants.PLAY_AREA_RATIO[0])] for _ in range(constants.PLAY_AREA_RATIO[1])]
        self.piece = None
        self.add_piece_to_board("TEEWEE")


    def get(self):
        return self.board

    # TODO
    # def add_piece_to_board(piece, position):
    #     

    def print_board(self):
        for row in self.board:
            print(row)

    # def step():
    #     for y in range(constants.PLAY_AREA_RATIO[1]):
    #         for x in range(constants.PLAY_AREA_RATIO[0]):

    def draw(self, pygame, screen):
        for y in range(constants.PLAY_AREA_RATIO[1]):
            for x in range(constants.PLAY_AREA_RATIO[0]):
                if self.board[y][x] != 0:
                    pygame.draw.rect(
                        screen,
                        self.piece.color,
                        pygame.Rect(
                            constants.PLAY_AREA_LOCATION[0] + x * constants.BLOCK_SIZE[0],
                            constants.PLAY_AREA_LOCATION[1] + y * constants.BLOCK_SIZE[1],
                            constants.BLOCK_SIZE[0],
                            constants.BLOCK_SIZE[1],
                        ),
                    )

    # Move piece to given location, assumes location is valid
    def move_piece(self, location):
        for y in range(len(self.piece.get_piece())):
            for x in range(len(self.piece.get_piece()[y])):
                if self.piece.get_piece()[y][x] != 0 and self.board[self.piece.get_location()[1]+y][self.piece.get_location()[0]+x] != 2:
                    self.board[self.piece.get_location()[1]+y][self.piece.get_location()[0]+x] = 0

        self.piece.set_location(location)
        for y in range(len(self.piece.get_piece())):
            for x in range(len(self.piece.get_piece()[y])):
                if self.piece.get_piece()[y][x] != 0:
                    self.board[self.piece.get_location()[1]+y][self.piece.get_location()[0]+x] = 1

    # Rotates the piece currently no checks being made
    def rotate_piece(self):
        self.print_board()
        self.piece.set_piece(self.piece.rotate())
        print("after rotation")
        self.print_board()
        self.move_piece(self.piece.get_location())



    def add_piece_to_board(self, piece):
        self.piece = p.Piece(piece)
        location = self.piece.get_location()
        #self.piece.setLocation(location)

        for y in range(len(self.piece.get_piece())):
            for x in range(len(self.piece.get_piece()[y])):
                if self.piece.get_piece()[y][x] != 0:
                    self.board[location[1]+y][location[0]+x] = piece