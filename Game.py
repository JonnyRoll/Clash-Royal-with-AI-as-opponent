import pygame
from BackEnd import *
from BackEnd.Arena import Arena
from BackEnd.Troops.Knight import Knight

pygame.init()

class Game:

    def __init__(self):
        # initializing the main variables
        self.screen = self.create_window(576, 1024)
        self.clock = pygame.time.Clock()
        self.arena : Arena = Arena()
        # The ground (prevents unnecessary loops to redraw it many times)
        self.ground = self.scale_image(self.arena.DrawGround())  # it never changes
        self.running = True

    def Run(self):
        """Control the game loop"""

        # test to see if the player will display on screen as expected
        test : Knight = Knight(3.1, 2.2)
        self.arena.stage[0][0].SpawnTroop(test)
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            self.screen.blit(self.ground)
            self.screen.blit(self.arena.DisplayTroop())

            pygame.display.flip() # displays the information
            self.clock.tick(60)


    def scale_image(self, image):
        """
        Rescales the image compared to the size of the size of the screen (window) we want to put it on
        """
        w, h = image.get_size()
        sw, sh = self.screen.get_size()

        scale = min(sw / w, sh / h)

        return pygame.transform.scale(
            image, (int(w * scale), int(h * scale))
        )


    def create_window(self, width, height):
        """Creates a window relative to the size of the screen we are on (scales it) """
        w, h = pygame.display.get_desktop_sizes()[0]
        scale = min(w / width, h / height) * 0.85

        return pygame.display.set_mode(
            (int(width * scale), int(height * scale))
        )


# This will run the game!
if __name__ == "__main__":
    game = Game()
    game.Run()


