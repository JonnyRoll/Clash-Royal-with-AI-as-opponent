import numpy as np
import pygame

from BackEnd.Troops import ATroop as ATroop
from BackEnd.Ground import *
from .SpacialGridCell import SpacialGridCell
from .Troops.ATroop import ATroop


class Arena:

    def __init__(self):
        self.col = 18
        self.row = 32
        self.groundLayer = np.array(
            [[Grass() for _ in range(self.col)] for _ in range(self.row)]
            , dtype=AGround
        )
        self.RiverRows(15)

        # filling the array right away
        self.spatialGrid = np.array(
            [[SpacialGridCell() for _ in range(4)] for _ in range(8)],
            dtype= SpacialGridCell
        )

    # region filling array
    def RiverRows(self, startRowIndx: int):
        for row in range(2):
            for col in range(self.col):
                self.groundLayer[row + startRowIndx, col] = Water()
                self.MakeBridge(row + startRowIndx)

    def MakeBridge(self, rowIndex: int):
        for index in range(2, 5):
            self.groundLayer[rowIndex, index] = Grass()
            self.groundLayer[rowIndex, -(index + 1)] = Grass()
    # end region

    # region Display #

    def DrawGround(self) -> pygame.Surface:
        groundAccumulator = pygame.Surface((576, 1024))
        colour : bool = True
        for row in range(self.row):
            for col in range(self.col):
                groundAccumulator.blit(self.groundLayer[row][col].Draw(colour), (col * self.row, row * self.row))
                colour = not colour
            colour = not colour

        return groundAccumulator


    def AllTroopsOnBoard(self) -> list[ATroop]:
        """Returns a list of all the trops currently on the board"""

        # Accumulator : stores all the troops we have seen on the arena so far
        allTroops: list[ATroop] = []

        # clarifies that cell is a spacial grid cell
        cell: SpacialGridCell
        for cell in self.spatialGrid.flat:
            allTroops.extend(cell.AllTroops())

        return allTroops

    def DisplayTroop(self) -> pygame.Surface:
        """Displays all the troops that are on the board"""

        # Accumulator : displays all the troops on the board thus far
        troopAccumulator = pygame.Surface((576, 1024), pygame.SRCALPHA)
        allTroops : list[ATroop] = self.AllTroopsOnBoard()

        for troop in allTroops:
            troopAccumulator.blit(troop.Draw(), (troop.col, troop.row))

        return troopAccumulator

    # end region

    # region movement

    def UpdatePlayerPositon(self, timeElapsed : float):
        allTroops : list[ATroop] = self.AllTroopsOnBoard()

        for troop in allTroops:
            troop.UpdatePosition(timeElapsed)

    #end region


