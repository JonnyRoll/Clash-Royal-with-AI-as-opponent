from .ATroop import ATroop
import pygame

class Knight(ATroop):

    def __init__(self, coordinates : pygame.Vector2, inBlueTeam : bool):
        super().__init__(coordinates, 55, inBlueTeam)

    def Draw(self)-> pygame.Surface:
        """Draws the image associated with the knight based on which team (currently only one have to add the second one later)"""
        return pygame.image.load("assets/Troops/Knight/Kinght.png").convert_alpha()

    def canFly(self) -> bool:
        """Checks if this troop is a flyting troop"""
        return False

    def CreateHitBox(self, position: pygame.Vector2) -> pygame.Rect:
        rect = pygame.Rect(0, 0, 24, 30) # (x, y, width, height)
        rect.center = position
        rect.move_ip(-2,10) # readjusting the coordinate position to fit the character
        return rect
