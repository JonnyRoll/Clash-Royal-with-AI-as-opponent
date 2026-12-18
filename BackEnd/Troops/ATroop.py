from abc import ABC, abstractmethod

import math
import pygame

from BackEnd.AContent import AContent

# this prevents circular import error
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from BackEnd.Team import Team

class ATroop (AContent, ABC):

    def __init__(self, coordinates : pygame.Vector2, speed : float):
        """
        Creates an instance of the parent of the troop

        coordinates ; the coordinates of the troop
        speed : the number of pixes the moves per second
        relativeInfluenceConst : Determines the relative influence of the pole, current position and destination
        """
        self.position : pygame.Vector2 = coordinates
        self.speed = speed
        self.relativeInfluenceConst = 1
        self.hitbox = self.CreateHitBox(self.position)
        self.target = None

    # region abstract method
    @abstractmethod
    def Draw(self) -> pygame.Surface:
        """Displays the troop"""
        pass

    @abstractmethod
    def canFly(self) -> bool:
        """Checks if this troop is a flyting troop"""
        pass

    @abstractmethod
    def CreateHitBox(self, position: pygame.Vector2) -> pygame.Rect:
        """Creates a hitbox for this troop in reference to his center point"""
        pass


    # end region

    # region public methods

    def UpdatePosition(self, newPosition :pygame.Vector2):
        """Updates this troops position to the given position"""
        self.position = newPosition
        self.hitbox = self.CreateHitBox(newPosition)

    def FindNewPosition(self, timeElapsed : float, bridgePoint : pygame.Vector2) -> pygame.Vector2:
        """Finds the position the player will move towards in the next fram"""

        self.relativeInfluenceConst = min(1.0, self.relativeInfluenceConst + timeElapsed * 0.5)  # updates the pull strength of the pole (curving the entity path)

        linePath = self.bezierFormula(pygame.Vector2(bridgePoint.x, self.position.y), bridgePoint)
        trigAngles = self.Trig(linePath)

        newX = timeElapsed * self.speed * trigAngles.x + self.position.x
        newY = timeElapsed * self.speed * trigAngles.y + self.position.y

        return pygame.Vector2(newX, newY)

    def Trig(self, destination : pygame.Vector2) -> pygame.Vector2:
        """Finds the amount this troops needs to move in the x direction and in the y direction"""

        dx = destination.x - self.position.x
        dy = destination.y - self.position.y
        diagonalLine = ((dx ** 2) + (dy ** 2)) ** 0.5  # (a ** 2) + (b ** 2) = c ** 2

        xAngle = dx/diagonalLine
        yAngle = dy/diagonalLine

        return pygame.Vector2(xAngle, yAngle)

    def bezierFormula(self, controlPoint : pygame.Vector2, destination : pygame.Vector2) -> pygame.Vector2:
        """
        Computes which points we will be moving towards using the bezier formula. (return 0.1 % of the formula, so just next point)
        It allows you to compute the parameter of a line given a point which the line will be pulled towards
        """
        return (
                (1 - self.relativeInfluenceConst) ** 2 * self.position
                + 2 * (1 - self.relativeInfluenceConst) * self.relativeInfluenceConst * controlPoint
                + self.relativeInfluenceConst ** 2 * destination
        )

    # end region

    # region enemy finding

    def findTarget(self, enemyTeam: "Team"):
        """Determines which enemy troop or tower this troop will move towards or attack"""

        # currently we only care about minimum range we will deal with the range and stuf later
        closestEnemyDistance = float("inf")  # starting point is infinity so stm will always be closer...
        closestEnemy = None
        for enemyTroops in enemyTeam.Troops:
            distance = self.position.distance_squared_to(enemyTroops.position)
            closestEnemyDistance = min(closestEnemyDistance, distance)
            closestEnemy = enemyTroops if closestEnemyDistance == distance else closestEnemy

        for towers in enemyTeam.Towers:
            distance = self.position.distance_squared_to(towers.position)
            closestEnemyDistance = min(closestEnemyDistance, distance)
            closestEnemy = towers if closestEnemyDistance == distance else closestEnemy

        self.target = closestEnemy

    #end region

    # region movement

    def Action(self, timeElapsed : float, waterTile : list[pygame.Rect]):
        self.Move(timeElapsed, waterTile)

    def Move(self, timeElapsed : float, waterTile : list[pygame.Rect]):
        """Checks where this troop should move while ensuing they don't step on water"""

        # if the toop doesnt have a target he doesn't move
        if self.target is None:
            return

        pos = self.FindNewPosition(timeElapsed, self.target.position)

        # checks if the player should move diagonally, vertically or horizontally.
        for possibleNewPosition in (pos, pygame.Vector2(self.position.x + self.speed * timeElapsed, pos.y), pygame.Vector2(pos.x, self.position.y)):

            if self.canFly() or self.CreateHitBox(possibleNewPosition).collidelist(waterTile) == -1: # if the troop can fly or doesn't collide with water
                self.UpdatePosition(possibleNewPosition)
                return

    # end region