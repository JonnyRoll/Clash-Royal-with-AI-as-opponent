import pygame

from BackEnd.Towers.ATower import ATower


class KingTower(ATower):

    def __init__(self, blueTeam: bool):
        super().__init__(blueTeam)


    def Draw(self, isBlueTeam : bool)-> pygame.Surface:
        """Draws the image associated with the KingTower"""
        return pygame.image.load("assets/Towers/BlueKingTower.png").convert_alpha() if isBlueTeam else pygame.image.load("assets/Towers/RedKingTower.png").convert_alpha()

    def DefinPosition(self, blueTeam: bool) -> pygame.Vector2:
        return pygame.Vector2(288, 944) if blueTeam else pygame.Vector2(288, 65)