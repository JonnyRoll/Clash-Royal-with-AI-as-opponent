import numpy as np
import pygame

from BackEnd.Ground import *
from .Team import Team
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

        self.blueTeam = Team(True)
        self.redTeam = Team(False)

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

        pygame.draw.circle(groundAccumulator, (255, 0, 0), pygame.Vector2(288, 944), 7)

        return groundAccumulator


    def DisplayAllPieces(self) -> pygame.Surface:
        """Displays all the troops that are on the board"""

        # Accumulator : displays all the troops on the board thus far
        troopAccumulator = pygame.Surface((576, 1024), pygame.SRCALPHA)

        troopAccumulator.blit(self.DisplayAllTeamPieces(self.blueTeam))
        troopAccumulator.blit(self.DisplayAllTeamPieces(self.redTeam))

        return troopAccumulator


    def DisplayAllTeamPieces(self, team : Team) -> pygame.Surface:

        # Accumulator : displays all the troops on the board thus far
        troopAccumulator = pygame.Surface((576, 1024), pygame.SRCALPHA)

        for troop in team.Troops:
            image = troop.Draw(team.colour)
            rect = image.get_rect(center=troop.coordinates)  # makes the troop coordinates the center of the troop
            troopAccumulator.blit(image, rect)

        for tower in team.Towers:
            image = tower.Draw(team.colour)
            rect = image.get_rect(center=tower.coordinates)  # makes the troop coordinates the center of the troop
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
        for troop in self.AllTroops():
            pygame.draw.rect(
                hitBoxAccumulator,
                (255, 0, 0),
                troop.hitbox,
                1
            )
            pygame.draw.circle(hitBoxAccumulator, (255, 50, 0), troop.coordinates, troop.radiusRange, 1)

        for towers in self.redTeam.Towers | self.blueTeam.Towers:
            pygame.draw.rect(
                hitBoxAccumulator,
                (255, 0, 0),
                towers.hitbox,
                3
            )
            pygame.draw.circle(hitBoxAccumulator, (255, 50, 0), towers.coordinates, towers.radiusRange, 1)

        return hitBoxAccumulator
    # end region

    # region main Action per frame

    def FrameAction(self, timeElapsed : float):
        """This method will be called in every fram"""

        self.blueTeam.FindTargets(timeElapsed, self.redTeam, self.waterTiles)
        self.redTeam.FindTargets(timeElapsed, self.blueTeam, self.waterTiles)

        self.Action(timeElapsed)

    def Action(self, timeElapsed : float):
        """Does the required action for every content on the board currently. """
        for troop in self.AllTroops():
            troop.Action(timeElapsed, self.waterTiles)

    def AllTroops(self) -> list[ATroop]:
        """returns a list of all the troops from both teams"""
        return self.blueTeam.Troops + self.redTeam.Troops



    # end region


