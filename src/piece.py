import constants

class Piece:
    def __init__(self, name):
        self.location = (3, 1)  # Default starting location
        self.color = constants.BLOCKS[name.upper()][1]
        self.piece = constants.BLOCKS[name.upper()][0]

    def rotate(self):
        return list(zip(*self.piece[::-1]))
    
    def get_piece(self):
        return self.piece
    
    def set_piece(self, new_piece):
        self.piece = new_piece

    def get_location(self):
        return self.location
    
    def set_location(self, new_location):
        self.location = new_location

    def __str__(self):
        return f"{self.color} {self.piece} {self.location}"