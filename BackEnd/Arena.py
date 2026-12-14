import numpy as np
import pygame
from BackEnd.Ground import *
from BackEnd.Cell import Cell


class Arena:

    def __init__(self):
        self.grid = np.empty((32, 18), dtype=Cell)

        self.fillSide()
        self.RiverRows(15)


    def fillSide(self, rowOffset : int = 0):
        for row in range(32):
            if row == 15 or row == 16:
                continue
            for col in range(18):
                self.grid[row + rowOffset, col] = Cell()

    def RiverRows(self, startRowIndx : int):
            for row in range(2):
                for col in range(18):
                    self.grid[row + startRowIndx, col] = Cell(Water())
                    self.MakeBridge(row + startRowIndx)


    def MakeBridge(self, rowIndex :int):
        for index in range(2,5):
            self.grid[rowIndex, index] = Cell()
            self.grid[rowIndex, -(index + 1)] = Cell()

    def DrawGround(self) -> pygame.Surface:
        rows, cols = self.grid.shape

        groundAccumulator = pygame.Surface((576, 1024))
        colour : bool = True
        for row in range(rows):
            for col in range(cols):
                groundAccumulator.blit(self.grid[row][col].DrawGround(colour), (col * 32, row*32))
                colour = not colour
            colour = not colour

        return groundAccumulator


