from abc import ABC, abstractmethod
import pygame

class ATroop (ABC):

    def __init__(self, coordinates : pygame.Vector2, speed : float):
        """
        Creates an instance of the parent of the troop

        coordinates ; the coordinates of the troop
        speed : the number of pixes the moves per second
        relativeInfluenceConst : Determines the relative influence of the pole, current position and destination
        """
        self.coordinates : pygame.Vector2 = coordinates
        self.speed = speed
        self.relativeInfluenceConst = 1
        self.hitbox = self.CreateHitBox(self.coordinates)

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

    def DetermineWhichBridge(self) -> pygame.Vector2:
        """Check the distance between the troop and both bridges to see which one is closer, the troop will always move to the closer bridge"""
        distanceLeft = self.coordinates.distance_squared_to(pygame.Vector2(120,510)) # the left bridge
        distanceRight = self.coordinates.distance_squared_to(pygame.Vector2(470,510)) # the right bridge

        return pygame.Vector2(120,510) if distanceLeft < distanceRight else pygame.Vector2(470,510)

    def UpdatePosition(self, newPosition :pygame.Vector2):
        """Updates this troops position to the given position"""
        self.coordinates = newPosition
        self.hitbox = self.CreateHitBox(newPosition)

    def FindNewPosition(self, timeElapsed : float, bridgePoint : pygame.Vector2) -> pygame.Vector2:
        """Finds the position the player will move towards in the next fram"""

        self.relativeInfluenceConst = min(1.0, self.relativeInfluenceConst + timeElapsed * 0.5)  # updates the pull strength of the pole (curving the entity path)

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
