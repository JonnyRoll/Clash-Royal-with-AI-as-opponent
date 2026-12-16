import pygame
from .AGround import AGround

class Water (AGround):

    def Draw(self, colour : bool)-> pygame.Surface:
        return pygame.image.load("assets/Ground/Water/Water.png").convert_alpha()

    def isWater(self) -> bool:
        return True