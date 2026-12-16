from abc import ABC, abstractmethod
import pygame

class AGround (ABC):
    @abstractmethod
    def Draw(self, colour : bool) -> pygame.Surface:
        pass

    @abstractmethod
    def isWater(self) -> bool:
        pass


