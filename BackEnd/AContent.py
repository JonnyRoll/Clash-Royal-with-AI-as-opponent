from abc import ABC, abstractmethod
import pygame

class AContent(ABC):

    def __init__(self, coordinates : pygame.Vector2):
        self.coordinates = coordinates

    @abstractmethod
    def Draw(self, isBlueTeam : bool) -> pygame.Surface:
        """Displays the troop"""
        pass

    @abstractmethod
    def CreateHitBox(self, coordinates: pygame.Vector2) -> pygame.Rect:
        """Creates a hitbox for this troop in reference to his center point"""
        pass

