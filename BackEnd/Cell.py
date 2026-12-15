import pygame
import numpy as np
from pygame import Rect

from . import Grass
from .Troops.ATroop import ATroop
from .Ground import AGround


class Cell:

    def __init__(self, ground : AGround = Grass()):
        self.ground = ground
        self.troops : list[ATroop] = []

    def DrawGround(self, colour : bool)-> pygame.Surface:
        """Draws this cell's ground"""
        return self.ground.Draw(colour)

    def DrawTroops(self) -> pygame.Surface :
        """Draws all the troops within this cell"""

        # Accumulator : stores all the troops displayed so far
        troopDrawn : pygame.Surface = pygame.Surface((50, 50), pygame.SRCALPHA)
        for troop in self.troops:
            troopDrawn.blit(troop.Draw(), (troop.col, troop.row))

        return troopDrawn



    def SpawnTroop(self, Troop : ATroop):
        """Adds the newly created troop to this cell"""
        self.troops.append(Troop)