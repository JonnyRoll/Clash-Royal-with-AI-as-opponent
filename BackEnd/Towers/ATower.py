from abc import ABC, abstractmethod
import pygame

from BackEnd.AContent import AContent


class ATower(AContent, ABC):

    def __init__(self, coordinates : pygame.Vector2):
        super().__init__(coordinates, 250)

