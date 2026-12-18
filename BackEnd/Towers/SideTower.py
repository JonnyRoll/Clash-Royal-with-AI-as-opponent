import pygame

from BackEnd.Towers.ATower import ATower


class SideTower(ATower):

    def __init__(self, blueTeam: bool, colPosition : int):
        super().__init__(blueTeam)
        self.position.x = colPosition


    def Draw(self, isBlueTeam : bool)-> pygame.Surface:
        """Draws the image associated with the KingTower"""
        return pygame.image.load("assets/Towers/sideTowerBlue.png").convert_alpha() if isBlueTeam else pygame.image.load("assets/Towers/sideTowerRed.png").convert_alpha()

    def DefinPosition(self, blueTeam: bool) -> pygame.Vector2:
        """Defins the y-axis position of the two side towers"""
        return pygame.Vector2(0, 832) if blueTeam else pygame.Vector2(0, 192)