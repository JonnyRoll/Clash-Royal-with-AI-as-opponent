from .ATroop import ATroop
import pygame

class Knight(ATroop):

    def __init__(self, row: float, col: float):
        super().__init__(row, col, 55)

    def Draw(self)-> pygame.Surface:
        """Draws the image associated with the knight based on which team (currently only one have to add the second one later)"""
        return pygame.image.load("assets/Troops/Knight/Kinght.png").convert_alpha()

    def move(self, rowMovement : float, colMovement : float):
        self.row += rowMovement
        self.col += colMovement