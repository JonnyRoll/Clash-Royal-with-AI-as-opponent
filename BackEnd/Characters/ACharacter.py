from abc import ABC, abstractmethod
import pygame

class ACharacter (ABC):
    @abstractmethod
    def Draw(self, colour : bool) -> pygame.Surface:
        pass
