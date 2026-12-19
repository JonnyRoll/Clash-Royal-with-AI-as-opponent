from abc import ABC, abstractmethod
import pygame

class AContent(ABC):

    def __init__(self, coordinates : pygame.Vector2, radiusRange : int):
        self.coordinates = coordinates
        self.hitbox = self.CreateHitBox(self.coordinates)
        self.radiusRange = radiusRange

    @abstractmethod
    def Draw(self, isBlueTeam : bool) -> pygame.Surface:
        """Displays the troop"""
        pass

    @abstractmethod
    def CreateHitBox(self, coordinates: pygame.Vector2) -> pygame.Rect:
        """Creates a hitbox for this troop in reference to his center point"""
        pass



