import pygame

from BackEnd.Towers.ATower import ATower


class KingTower(ATower):

    def __init__(self, coordinates : pygame.Vector2):
        super().__init__(coordinates)


    def Draw(self, isBlueTeam : bool)-> pygame.Surface:
        """Draws the image associated with the KingTower"""
        return pygame.image.load("assets/Towers/BlueKingTower.png").convert_alpha() if isBlueTeam else pygame.image.load("assets/Towers/RedKingTower.png").convert_alpha()

    def CreateHitBox(self, coordinates: pygame.Vector2) -> pygame.Rect:
        rect = pygame.Rect(0, 0, 128, 100)  # (x, y, width, height)
        rect.center = coordinates
        rect.move_ip(0, 10)  # readjusting the coordinate coordinates to fit the character
        return rect