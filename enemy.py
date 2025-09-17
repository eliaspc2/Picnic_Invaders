from random import *
from configs import *
from character import *
from bullet import *

class Enemy(Character):
    def __init__(self, x: int, y: int, etype=enemy_types.ANT, dir_ini=direction.RIGHT):
        super().__init__(etype["skin"], x, y)
        self.__skin = etype["skin"]
        self.__lives = etype["lives"]
        self.__dir = dir_ini
        self.__vx = speed.ENEMY_X
        self.__step_y = speed.ENEMY_Y
        self.__alive = True
        self.__cooldown = randint(enemy_bullet.MIN_COOLDOWN, enemy_bullet.MAX_COOLDOWN)
        self.__bullet = None

    def hit_boundry(self):
        self._y += self.__step_y
        self.__dir *= -1

    def update(self, player):
        if not self.__alive:
            return False

        self._x += self.__dir * self.__vx

        # verificar limites horizontais
        if self._x < self._min_x:
            self._x = self._min_x
            self.hit_boundry()
        elif self._x > self._max_x:
            self._x = self._max_x
            self.hit_boundry()

        if self.colides(player):
            for _ in range(3):
                player.lose_life()

        return True

    def shot(self) -> bool:
        self.__lives -= 1
        if self.__lives == 0:
            audio.ENEMY_DIE.play()
            self.__alive = False
            return False
        return True

    def fire(self):
        audio.ENEMY_FIRE.play()
        b_x = self._x + (self._image.get_width() - bullet_type.POO["skin"].get_width()) // 2
        b_y = self._y + self._image.get_height()
        self.__bullet = Bullet(b_x, b_y, bullet_type.POO)

    def get_bullet(self):
        return self.__bullet

    def reset_bullet(self, num_enemies):
        total = (formation.NUM_FLIES + formation.NUM_ANTS) * formation.COLS
        factor = (num_enemies - 1) / max(1, total - 1)
        max_cooldown = int(enemy_bullet.MAX_COOLDOWN * (0.25 + 0.75 * factor))
        self.__bullet = None
        self.__cooldown = randint(enemy_bullet.MIN_COOLDOWN, max_cooldown)

    def update_bullet(self, player, num_enemies):
        total = (formation.NUM_FLIES + formation.NUM_ANTS) * formation.COLS
        factor = (num_enemies - 1) / max(1, total - 1)
        max_cooldown = int(enemy_bullet.MAX_COOLDOWN * (0.25 + 0.75 * factor))

        self.__cooldown -= 1

        if self.__cooldown == 0:
            self.fire()
            return

        if not self.__bullet:
            return

        if not self.__bullet.update():
            self.reset_bullet(num_enemies)
            return

        if self.__bullet.colides(player):
            self.reset_bullet(num_enemies)
            player.lose_life()

    def draw_bullet(self, surface):
        if self.__bullet:
            self.__bullet.draw(surface)

    @classmethod
    def create_group(cls):
        enemies = []

        # FLIES
        for r in range(formation.NUM_FLIES):
            for c in range(formation.COLS):
                x = formation.START_X + c * formation.GAP_X
                y = formation.START_Y + r * formation.GAP_Y
                enemies.append(Enemy(x, y, enemy_types.FLY))

        # ANTS
        for r in range(formation.NUM_ANTS):
            for c in range(formation.COLS):
                x = formation.START_X + c * formation.GAP_X
                y = formation.START_Y + (formation.NUM_FLIES + r) * formation.GAP_Y
                enemies.append(Enemy(x, y, enemy_types.ANT))

        return enemies