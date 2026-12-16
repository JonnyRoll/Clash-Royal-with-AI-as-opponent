import pygame
from .AGround import AGround

class Grass (AGround):

    def Draw(self, colour : bool)-> pygame.Surface:
        return pygame.image.load("assets/Ground/Grass/Grass1.png").convert_alpha() if colour else pygame.image.load("assets/Ground/Grass/Grass2.png").convert_alpha()

    def isWater(self) -> bool:
        return False