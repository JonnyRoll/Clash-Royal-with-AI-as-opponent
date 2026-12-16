import numpy as np
import pygame

from BackEnd.Troops import ATroop as ATroop
from BackEnd.Ground import *
from .SpacialGridCell import SpacialGridCell
from .Troops.ATroop import ATroop


class Arena:

    def __init__(self):
        self.waterTiles = []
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
                if col == 2 or col == 3 or col == 4:
                    self.groundLayer[row + startRowIndx, col] = Grass()
                else:
                    self.groundLayer[row + startRowIndx, col] = Water()
                    self.waterTiles.append(pygame.Rect(col * 32, (row + startRowIndx) * 32, 32, 32))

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

        #Drawing the water hit box
        #parameter; surface to draw to, color, the position, outline thickness
        for waterRect in self.waterTiles:
            pygame.draw.rect(
                groundAccumulator,
                (255, 0, 0),
                waterRect,
                1
            )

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
            image = troop.Draw()
            rect = image.get_rect(center = troop.coordinates) # makes the troop coordinates the center of the troop
            troopAccumulator.blit(image, rect)

            # draws the hit box for every troop (this should be in a method inside troop)
            pygame.draw.rect(
                troopAccumulator,
                (255, 0, 0),
                troop.CreateHitBox(troop.coordinates),
                1
            )

        return troopAccumulator

    # end region

    # region movement

    def UpdateTroopPositon(self, timeElapsed : float):
        """Updates the position of each troop that currently exits on the board given the time passed since last frame"""
        allTroops : list[ATroop] = self.AllTroopsOnBoard()

        for troop in allTroops:

            possiblePosition = troop.NewPosition(timeElapsed)

            DiagonalHitbox = troop.CreateHitBox(possiblePosition)

            # if there is no collision between this hit box and any hit box in the list then it will return -1; if collides will return first rect it collides with
            if troop.canFly() or DiagonalHitbox.collidelist(self.waterTiles) == -1:
                troop.UpdatePosition(possiblePosition)
            else:
                troop.UpdatePosition(pygame.Vector2(possiblePosition.x, troop.coordinates.y))
    #end region


