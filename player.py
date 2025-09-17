from bullet import *
from character import Character
from configs import audio, bullet_type, window, boundry, skin, speed, direction, player as player_cfg

class Player(Character):
    def __init__(self):

        start_x = (window.WIDTH - skin.PLAYER.get_width()) // 2
        start_y = boundry.BOTTOM - skin.PLAYER.get_height()

        super().__init__(skin.PLAYER, start_x, start_y)

        self.__lives = player_cfg.START_LIVES
        self.__speed = speed.PLAYER
        self.__cooldown = 0
        self.__bullets = []

    def move(self, dir):
        if dir == direction.LEFT:
            self._x -= self.__speed
        if dir == direction.RIGHT:
            self._x += self.__speed

        # limites
        if self._x < self._min_x:
            self._x = self._min_x
        if self._x > self._max_x:
            self._x = self._max_x

    def fire(self):
        if self.__cooldown != 0:
            return
        audio.PLAYER_FIRE.play()
        img = bullet_type.NAPKIN["skin"]  # ou bullet_types.POO
        b_x = self._x + (self._image.get_width() - img.get_width()) // 2
        b_y = self._y - img.get_height() + 4
        self.__bullets.append(Bullet(b_x, b_y, bullet_type.NAPKIN))
        self.__cooldown = player_cfg.COOLDOWN_FRAMES

    def draw_bullets(self, surface, enemies):
        bullet_remove = None
        bullet_pop = False

        if self.__cooldown > 0:
            self.__cooldown -= 1

        if not self.__bullets:
            return

        for bullet in self.__bullets:
            for enemy in enemies:
                if bullet.colides(enemy):
                    enemy.shot()
                    bullet_remove = bullet
                if enemy.get_bullet() and bullet.colides(enemy.get_bullet()):
                    enemy.reset_bullet(len(enemies))
                    bullet_remove = bullet
            bullet.draw(surface)
            if not bullet.update():
                bullet_pop = True

        if bullet_remove:
            self.__bullets.remove(bullet_remove)
            return
        if bullet_pop:
            self.__bullets.pop(0)

    def lose_life(self):
        self.__lives -= 1
        if self.__lives == 0:
            audio.PLAYER_HIT.play()
        return self.__lives > 0

    def get_lives(self):
        return self.__lives
