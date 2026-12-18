import pygame
import numpy as np
from pygame import Rect

from BackEnd.Towers.ATower import ATower
from BackEnd.Towers.KingTower import KingTower
from BackEnd.Towers.SideTower import SideTower
from BackEnd.Troops.ATroop import ATroop


class Team:

    def __init__(self, isBlueTeam : bool):
        self.Troops : list[ATroop] = []
        self.Towers : set[ATower] = self.CreateTowers(isBlueTeam)

    def CreateTowers(self, isBlueTeam : bool) -> set:
        return {KingTower(isBlueTeam), SideTower(isBlueTeam, 112), SideTower(isBlueTeam, 464)}

    def SpawnTroop(self, troop : ATroop):
        self.Troops.append(troop)
