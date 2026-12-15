from abc import ABC, abstractmethod
import pygame

class ATroop (ABC):

    def __init__(self, row : float, col : float):
        """Each troop will need more information when we create it, it's just not needed right now"""
        self.row = row
        self.col = col

    @abstractmethod
    def Draw(self) -> pygame.Surface:
        pass
