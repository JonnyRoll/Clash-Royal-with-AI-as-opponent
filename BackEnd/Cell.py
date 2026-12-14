import pygame
import numpy as np

from . import Grass
from .Characters.ACharacter import ACharacter
from .Ground import AGround


class Cell:

    def __init__(self, ground : AGround = Grass()):
        self.ground = ground
        self.characters : list[ACharacter] = []

    def DrawGround(self, colour : bool)-> pygame.Surface:
        return self.ground.Draw(colour)