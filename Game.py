import pygame
from BackEnd import *
from BackEnd.Arena import Arena

pygame.init()


def scale_image(image, screen):
    """
    Rescales the image compared to the size of the size of the screen (window) we want to put it on
    """
    w, h = image.get_size()
    sw, sh = screen.get_size()

    scale = min(sw / w, sh / h)

    return pygame.transform.scale(
        image, (int(w * scale), int(h * scale))
    )


def create_window(width, height):
    """Creates a window relative to the size of the screen we are on (scales it) """
    w, h = pygame.display.get_desktop_sizes()[0]
    scale = min(w / width, h / height) * 0.85

    return pygame.display.set_mode(
        (int(width * scale), int(height * scale))
    )


# initializing the main variables
screen = create_window(576, 1024 )
clock = pygame.time.Clock()
arena = Arena()

# The ground (prevents unnecessary loops to redraw it many times)
ground = scale_image(arena.DrawGround(), screen) # it never changes

# the main loop of the game
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.blit(ground)

    pygame.display.flip()
    clock.tick(60)


