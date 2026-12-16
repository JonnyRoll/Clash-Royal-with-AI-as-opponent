from .ATroop import ATroop
import pygame

class Knight(ATroop):

    def __init__(self, coordinates : pygame.Vector2):
        super().__init__(coordinates, 55)

    def Draw(self)-> pygame.Surface:
        """Draws the image associated with the knight based on which team (currently only one have to add the second one later)"""
        return pygame.image.load("assets/Troops/Knight/Kinght.png").convert_alpha()

    def canFly(self) -> bool:
        """Checks if this troop is a flyting troop"""
        return False
