from abc import ABC, abstractmethod

import math
import pygame
from numpy.ma.core import diagonal

from BackEnd.AContent import AContent

# this prevents circular import error
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from BackEnd.Team import Team

class ATroop (AContent, ABC):

    def __init__(self, coordinates : pygame.Vector2, speed : float, radiusRange : int):
        """
        Creates an instance of the parent of the troop

        coordinates ; the coordinates of the troop
        speed : the number of pixes the moves per second
        relativeInfluenceConst : Determines the relative influence of the pole, current coordinates and destination
        """
        super().__init__(coordinates, radiusRange)
        self.speed = speed
        self.relativeInfluenceConst = 0.1
        self.target = None

    # region abstract method

    @abstractmethod
    def canFly(self) -> bool:
        """Checks if this troop is a flyting troop"""
        pass

    # end region

    # region public methods

    def UpdateCoordinates(self, newCoordinates :pygame.Vector2):
        """Updates this troops coordinates to the given coordinates"""
        self.coordinates = newCoordinates
        self.hitbox = self.CreateHitBox(newCoordinates)

    def FindNewCoordinates(self, timeElapsed : float, bridgePoint : pygame.Vector2) -> pygame.Vector2:
        """Finds the coordinates the player will move towards in the next fram"""

        self.relativeInfluenceConst = min(1.0, self.relativeInfluenceConst + timeElapsed * 0.1)  # updates the pull strength of the pole (curving the entity path)

        linePath = self.bezierFormula(pygame.Vector2(bridgePoint.x, self.coordinates.y), bridgePoint)
        trigAngles = self.Trig(linePath)

        newX = timeElapsed * self.speed * trigAngles.x + self.coordinates.x
        newY = timeElapsed * self.speed * trigAngles.y + self.coordinates.y

        return pygame.Vector2(newX, newY)

    def Trig(self, destination : pygame.Vector2) -> pygame.Vector2:
        """Finds the amount this troops needs to move in the x direction and in the y direction"""

        dx = destination.x - self.coordinates.x
        dy = destination.y - self.coordinates.y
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
                (1 - self.relativeInfluenceConst) ** 2 * self.coordinates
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
            distance = self.coordinates.distance_squared_to(enemyTroops.coordinates)
            closestEnemyDistance = distance if (distance < self.radiusRange**2 and distance < closestEnemyDistance) else closestEnemyDistance  # we use the square since we check square everywhere else
            closestEnemy = enemyTroops if closestEnemyDistance == distance else closestEnemy

        for towers in enemyTeam.Towers:
            distance = self.coordinates.distance_squared_to(towers.coordinates)
            closestEnemyDistance = min(closestEnemyDistance, distance)
            closestEnemy = towers if closestEnemyDistance == distance else closestEnemy

        self.target = closestEnemy

    #end region

    # region movement

    def Action(self, timeElapsed : float, waterTiles : list[pygame.Rect]):
        """Computes the action of the player in every fram of the game"""
        self.Move(timeElapsed, waterTiles)

    def Move(self, timeElapsed : float, waterTile : list[pygame.Rect]):
        """Checks where this troop should move while ensuing they don't step on water"""

        # FIXME: Troops can go over the bridge if the time passed is very large (example lag).

        # if the toop doesnt have a target he doesn't move
        if self.target is None:
            return

        # checks where the troop should move to on the next frame in this order, diagonally, vertically, or horizontally.
        for candidate in self.GetCandidateCoordinates(timeElapsed):
            if candidate == self.coordinates:
                continue

            # if troops can fly water collision doesn't matter.
            if self.canFly() or self.CreateHitBox(candidate).collidelist(waterTile) == -1:
                self.UpdateCoordinates(candidate)
                return

    def GetCandidateCoordinates(self, timeElapsed : float) -> list[pygame.Vector2]:
        """Finds the three next possible coordinates the troop can be and returns them in a list"""

        # find the closest bridge to this troop (indicates where he would move to)
        closestBridgeX = min((112, 464), key=lambda x: abs(self.coordinates.x - x))
        singleAxisMovement = self.AxisDisplacement(timeElapsed, closestBridgeX)

        diagonalMove = self.FindNewCoordinates(timeElapsed, self.target.coordinates)
        verticalMove = pygame.Vector2(self.coordinates.x, self.coordinates.y + singleAxisMovement.y)
        horizontalMove = pygame.Vector2(self.coordinates.x + singleAxisMovement.x, self.coordinates.y)

        return [diagonalMove, verticalMove, horizontalMove]


    def AxisDisplacement(self, timeElapsed : float, closestBridgeX : int) -> pygame.Vector2:
        """Finds the number of pixels this troop will move if he only moves on a single axis and keeps the other one constant"""

        pixelsMovedThisFram = self.speed * timeElapsed

        dy = self.target.coordinates.y - self.coordinates.y  # vertical distance between player and target
        dx = closestBridgeX - self.coordinates.x  # Horizontal distance between player and the closest bridge.

        # the max distance this troop can move when moving one direction to progress on the board
        singleAxisMove = lambda axisDistance : max(-pixelsMovedThisFram, min(pixelsMovedThisFram, axisDistance))

        return pygame.Vector2(singleAxisMove(dx), singleAxisMove(dy))


    # end region