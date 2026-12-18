from abc import ABC, abstractmethod
import pygame

from BackEnd.AContent import AContent


class ATower(AContent):

    def __init__(self, blueTeam : bool):
        self.position : pygame.Vector2 = self.DefinPosition(blueTeam)
        self.blueTeam = blueTeam

    @abstractmethod
    def Draw(self) -> pygame.Surface:
        """Displays the troop"""
        pass

    @abstractmethod
    def DefinPosition(self, blueTeam: bool) -> pygame.Vector2:
        pass