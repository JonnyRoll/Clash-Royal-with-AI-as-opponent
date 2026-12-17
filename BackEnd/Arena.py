import numpy as np
import pygame

from BackEnd.Troops import ATroop as ATroop
from BackEnd.Ground import *
from .SpacialGridCell import SpacialGridCell
from .Troops.ATroop import ATroop


class Arena:

    def __init__(self):
        self.waterTiles : list[pygame.Rect] = []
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
        # Creates the river row and adds the water blocks to the list of waterTiles for collision detection
        for row in range(2):
            for col in range(self.col):
                if col == 2 or col == 3 or col == 4 or col == 13 or col == 14 or col == 15:
                    continue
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

        return groundAccumulator


    def AllTroopsOnBoard(self) -> list[ATroop]:
        """Returns a list of all the trops currently on the board"""
        # Accumulator : stores all the troops we have seen on the arena so far
        allTroops: list[ATroop] = []

        # clarifies that cell is a spacial grid cell
        cell: SpacialGridCell
        # goes threw every SpacialGridCell and says which entity is on the board
        for cell in self.spatialGrid.flat:
            allTroops.extend(cell.AllTroops())

        return allTroops

    def DisplayAllTroops(self) -> pygame.Surface:
        """Displays all the troops that are on the board"""

        # Accumulator : displays all the troops on the board thus far
        troopAccumulator = pygame.Surface((576, 1024), pygame.SRCALPHA)

        for troop in self.AllTroopsOnBoard():
            image = troop.Draw()
            rect = image.get_rect(center = troop.coordinates) # makes the troop coordinates the center of the troop
            troopAccumulator.blit(image, rect)

        return troopAccumulator

    def DisplayAllHitBoxs(self) -> pygame.Surface:
        """Displays all the hit box's of the water grounds and hit boxes of every troop currently on the board"""

        hitBoxAccumulator : pygame.Surface = pygame.Surface((576, 1024), pygame.SRCALPHA)

        # displaying all water hitbox's in blue
        for water in self.waterTiles:
            pygame.draw.rect(
                hitBoxAccumulator,
                (0, 0, 255),
                water,
                1
            )

        # display all the troop hit box in red
        for troop in self.AllTroopsOnBoard():
            pygame.draw.rect(
                hitBoxAccumulator,
                (255, 0, 0),
                troop.hitbox,
                1
            )

        return hitBoxAccumulator




    # end region

    # region movement

    def UpdateTroopPositon(self, timeElapsed : float):
        """Updates the position of each troop that currently exits on the board given the time passed since last frame"""

        #goes threw every troop on the board and find where the position on the next fram will be
        for troop in self.AllTroopsOnBoard():

            possiblePosition = troop.FindNewPosition(timeElapsed, troop.DetermineWhichBridge())
            # checks the new hit box of the player (ensure you don't go on water before actually doing the move)
            newHitbox = troop.CreateHitBox(possiblePosition)

            # if there is no collision between this hit box and any hit box in the list then it will return -1; if collides will return first rect it collides with
            if troop.canFly() or newHitbox.collidelist(self.waterTiles) == -1:
                troop.UpdatePosition(possiblePosition)
            else:
                troop.UpdatePosition(pygame.Vector2(possiblePosition.x, troop.coordinates.y))
    #end region


