import pygame
import numpy as np
from pygame import Rect

from . import Grass
from .Troops.ATroop import ATroop
from .Ground import AGround


class SpacialGridCell:

    def __init__(self):
        self.troops : list[ATroop] = []

    def AllTroops(self) -> list[ATroop]:
       """Find all the troops which are on this cell and return them"""
       return self.troops

    def SpawnTroop(self, Troop : ATroop):
        """Adds the newly created troop to this cell"""
        self.troops.append(Troop)