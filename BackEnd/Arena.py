import numpy as np
import pygame

from BackEnd.Troops import ATroop as ATroop
from BackEnd.Ground import *
from BackEnd.Cell import Cell


class Arena:

    def __init__(self):
        self.width = 18
        self.height = 32
        self.stage = np.empty((self.height, self.width), dtype=Cell)
        self.fillSide()
        self.RiverRows(15)

    # region Display #
    def fillSide(self, rowOffset : int = 0):
        for row in range(self.height):
            if row == 15 or row == 16:
                continue
            for col in range(self.width):
                self.stage[row + rowOffset, col] = Cell()

    def RiverRows(self, startRowIndx : int):
            for row in range(2):
                for col in range(self.width):
                    self.stage[row + startRowIndx, col] = Cell(Water())
                    self.MakeBridge(row + startRowIndx)


    def MakeBridge(self, rowIndex :int):
        for index in range(2,5):
            self.stage[rowIndex, index] = Cell()
            self.stage[rowIndex, -(index + 1)] = Cell()

    def DrawGround(self) -> pygame.Surface:
        groundAccumulator = pygame.Surface((576, 1024))
        colour : bool = True
        for row in range(self.height):
            for col in range(self.width):
                groundAccumulator.blit(self.stage[row][col].DrawGround(colour), (col * self.height, row * self.height))
                colour = not colour
            colour = not colour

        return groundAccumulator


    def DisplayTroop(self) -> pygame.Surface:
        """Displays all the troops that are on the board"""

        # Accumulator : displays all the troops on the board thus far
        troopAccumulator = pygame.Surface((576, 1024), pygame.SRCALPHA)

        for row in range(self.height):
            for col in range(self.width):
                troopAccumulator.blit(self.stage[row][col].DrawTroops(), (col * self.height, row * self.height))

        return troopAccumulator

    # end region

    # region adding player
    def SpawnTroop(self, row : int, col : int, Troop : ATroop):
        self.stage[row][col].SpawnTroop(Troop)


    # end region

