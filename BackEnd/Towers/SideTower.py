import pygame

from BackEnd.Towers.ATower import ATower


class SideTower(ATower):

    def __init__(self, coordinates : pygame.Vector2):
        super().__init__(coordinates)


    def Draw(self, isBlueTeam : bool)-> pygame.Surface:
        """Draws the image associated with the KingTower"""
        return pygame.image.load("assets/Towers/sideTowerBlue.png").convert_alpha() if isBlueTeam else pygame.image.load("assets/Towers/sideTowerRed.png").convert_alpha()

    def CreateHitBox(self, coordinates: pygame.Vector2) -> pygame.Rect:
        rect = pygame.Rect(0, 0, 66, 96)  # (x, y, width, height)
        rect.center = coordinates
        return rect