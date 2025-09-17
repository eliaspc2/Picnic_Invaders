from configs import *
from pygame import *

class Character:
    def __init__(self, image, x, y):
        self._image = image
        self._x = x
        self._y = y

        # limites da skin
        self._left_boundry = 0
        self._right_boundry = self._image.get_width()
        self._top_boundry = 0
        self._bottom_boundry = self._image.get_height()

        # limites do ecrã
        self._min_x = boundry.LEFT - self._left_boundry
        self._max_x = boundry.RIGHT - self._right_boundry
        self._min_y = boundry.TOP - self._top_boundry
        self._max_y = boundry.BOTTOM - self._bottom_boundry

    def draw(self, surface):
        surface.blit(self._image, (self._x, self._y))

    def _check_bounds(self):
        # verifica se está na área jogável
        if self._x < self._min_x:
            return False
        if self._x > self._max_x:
            return False
        if self._y < self._min_y:
            return False
        if self._y > self._max_y:
            return False
        return True

    def get_overlaping_area(self, skin, offset_x, offset_y):
        self_mask = pygame.mask.from_surface(self._image)
        who_mask = pygame.mask.from_surface(skin)
        return who_mask.overlap_area(self_mask, [self._x - offset_x, self._y - offset_y])

    # Verificar colisão
    def colides(self, who):
        return who.get_overlaping_area(self._image, self._x, self._y) > 0