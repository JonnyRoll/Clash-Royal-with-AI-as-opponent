import pygame
import numpy as np
from pygame import Rect

from BackEnd.Towers.ATower import ATower
from BackEnd.Towers.KingTower import KingTower
from BackEnd.Towers.SideTower import SideTower
from BackEnd.Troops.ATroop import ATroop


class Team:

    def __init__(self, isBlueTeam : bool):
        self.colour = isBlueTeam
        self.Troops : list[ATroop] = []
        self.Towers : set[ATower] = self.CreateTowers()

    def CreateTowers(self) -> set:
        return {KingTower(self.colour), SideTower(self.colour, 112), SideTower(self.colour, 464)}

    def SpawnTroop(self, troop : ATroop):
        self.Troops.append(troop)

    def FindTargets(self, timeElapsed : float, enemyTeam : Team, waterTiles : list[Rect]):

        # find's target for each troop and does the serifed action (based on its distance from target)
        for troop in self.Troops:
            troop.findTarget(enemyTeam)

        # TODO Should do the same thing for towers
