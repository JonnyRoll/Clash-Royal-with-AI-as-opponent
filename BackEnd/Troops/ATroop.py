from abc import ABC, abstractmethod
import pygame

class ATroop (ABC):

    def __init__(self, row : float, col : float, speed : float):
        """
        Creates an instance of the parent of the troop

        row : the row coordinate of the troop
        col : the column coordinate of the troop
        speed : the number of pixes the moves per second
        """
        self.row = row
        self.col = col
        self.speed = speed

    # region abstract method
    @abstractmethod
    def Draw(self) -> pygame.Surface:
        pass

    # end region

    # region public methods
    def UpdatePosition(self, timeElapsed : float):
        self.row += timeElapsed * self.speed

    # end region
