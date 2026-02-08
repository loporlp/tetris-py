# Example file showing a basic pygame "game loop"
import pygame
import constants
import board as b

# pygame setup
pygame.init()
screen = pygame.display.set_mode(constants.WINDOW_SIZE)
clock = pygame.time.Clock()
running = True

board = b.Board()

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                board.move_piece((board.piece.get_location()[0]-1, board.piece.get_location()[1]))
            elif event.key == pygame.K_RIGHT:
                board.move_piece((board.piece.get_location()[0]+1, board.piece.get_location()[1]))
            if event.key == pygame.K_UP:
                board.rotate_piece()

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("purple")

    # RENDER HERE
    
    pygame.draw.rect(screen, "blue", pygame.Rect(30, 30, constants.BLOCK_SIZE[0], constants.BLOCK_SIZE[1]))
    pygame.draw.rect(screen, "black", pygame.Rect(constants.PLAY_AREA_LOCATION[0], constants.PLAY_AREA_LOCATION[1], constants.PLAY_AREA_SIZE[0], constants.PLAY_AREA_SIZE[1]))
    board.draw(pygame, screen)
    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()
