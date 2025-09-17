from configs import bullet_type, boundry
from character import Character

class Bullet(Character):
    def __init__(self, x: int, y: int, btype=bullet_type.NAPKIN):
        super().__init__(btype["skin"], x, y)
        self.__speed = btype["speed"]

    def update(self) -> bool:
        self._y += self.__speed
        # Falso se sair do ecrã jogável
        return self._check_bounds()