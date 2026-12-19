import pygame
from BackEnd.Arena import Arena
from BackEnd.Troops.Knight import Knight

pygame.init()


def create_window(width, height):
    """Creates a window relative to the size of the screen we are on (scales it) """
    w, h = pygame.display.get_desktop_sizes()[0]
    scale = min(w / width, h / height) * 0.85

    return pygame.display.set_mode(
        (int(width * scale), int(height * scale))
    )


class Game:
    """This class holds all the variables and the main game running loop """

    def __init__(self):
        """Initializing the important variables for the game to run"""
        # initializing the main variables
        self.screen = create_window(576, 1024)
        self.clock = pygame.time.Clock()
        self.arena : Arena = Arena()
        # The ground (prevents unnecessary loops to redraw it many times)
        self.ground = self.scale_image(self.arena.DrawGround())  # it never changes
        self.running = True

    def scale_image(self, image):
        """
        Rescales the given image to fit withing this screen
        """
        w, h = image.get_size()
        sw, sh = self.screen.get_size()

        scale = min(sw / w, sh / h)

        return pygame.transform.scale(
            image, (int(w * scale), int(h * scale))
        )

    def RunLoop(self, dt : float):
        """
        this method will be called at every fram after making sure we didn't close the game!
        each operation will be doe per fram and movement will happen based on time passed since last call
        """
        self.screen.blit(self.ground)
        self.arena.FrameAction(dt) # what should be passed is the number of seconds passed between both calls
        self.screen.blit(self.scale_image(self.arena.DisplayAllPieces()))
        self.screen.blit(self.scale_image(self.arena.DisplayAllHitBoxs())) # this is just to show all the hit box's so it's kinda just for testing

    def Run(self):
        """Control the game loop, will be called in every fram"""

        # test to see if the player will display on screen as expected
        test : Knight = Knight(pygame.Vector2(200,550))
        self.arena.blueTeam.SpawnTroop(test)
        test : Knight = Knight(pygame.Vector2(300,650))
        self.arena.blueTeam.SpawnTroop(test)

        test1: Knight = Knight(pygame.Vector2(380, 250))
        self.arena.redTeam.SpawnTroop(test1)

        # the main loop (this runs every fram)
        while self.running:
            dt = self.clock.tick(60) / 1000.0  # see how many seconds elapsed ( has to called inside the loop)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            self.RunLoop(dt)
            pygame.display.flip() # displays the information
            self.clock.tick(60)




# This will run the game!
if __name__ == "__main__":
    game = Game()
    game.Run()


