import pygame
pygame.init()

class window:
    WIDTH = 1120 # tamanho da janela em largura
    HEIGHT = 747 # tamanho em altura
    ICON = pygame.image.load('imgs/icon.png')
    TITLE = "Picnic Invaders"
    FPS = 60

class audio:
    SPLASH = pygame.mixer.Sound("sounds/splash_music.mp3")
    AMBIENCE = pygame.mixer.Sound("sounds/play_ambience.mp3")
    ENEMY_DIE = pygame.mixer.Sound("sounds/enemy_die.mp3")
    ENEMY_FIRE = pygame.mixer.Sound("sounds/enemy_fire.mp3")
    PLAYER_FIRE = pygame.mixer.Sound("sounds/player_fire.mp3")
    PLAYER_HIT = pygame.mixer.Sound("sounds/player_hit.mp3")
    GAME_END = pygame.mixer.Sound("sounds/game_end.mp3")

    SPLASH.set_volume(0.5)
    AMBIENCE.set_volume(0.5)
    ENEMY_DIE.set_volume(0.7)
    ENEMY_FIRE.set_volume(0.6)
    PLAYER_FIRE.set_volume(0.6)
    PLAYER_HIT.set_volume(0.8)
    GAME_END.set_volume(0.5)

class interface:
    # Imagens principais
    BACKGROUND = pygame.transform.scale(
        pygame.image.load("imgs/backdrop.png"),
        (window.WIDTH, window.HEIGHT)
    )

    RELVA = pygame.transform.scale(
        pygame.image.load("imgs/relva.png"),
        (window.WIDTH, window.HEIGHT)
    )

    GAMEOVER = pygame.transform.scale(
        pygame.image.load("imgs/gameover.png"),
        (400, 400)
    )

    GAMEWIN = pygame.transform.scale(
        pygame.image.load("imgs/game_win.png"),
        (400, 400)
    )

    LIFE = pygame.transform.scale(
        pygame.image.load("imgs/life.png"),
        (40, 40)
    )

    FRUIT_BASKET = pygame.transform.scale(
        pygame.image.load("imgs/fruit_basket.png"),
        (200, 200)
    )

    SPLASH_SCREEN = pygame.transform.scale(
        pygame.image.load("imgs/splash.png"),
        (400, 400)
    )

class skin:
    PLAYER = pygame.transform.scale(
        pygame.image.load("imgs/hero.png"),
        (96, 96)
    )

    ENEMY_ANT = pygame.transform.scale(
        pygame.image.load("imgs/enemy_ant.png"),
        (34, 34)
    )
    ENEMY_FLY = pygame.transform.scale(
        pygame.image.load("imgs/enemy_fly.png"),
        (34, 34)
    )

    # Projéteis
    POO = pygame.transform.scale(
        pygame.image.load("imgs/fly_poo.png"),
        (24, 24)
    )
    NAPKIN = pygame.transform.scale(
        pygame.image.load("imgs/old_napkin.png"),
        (14, 14)
    )

class boundry:
    # limites do ecrã (margens de segurança)
    MARGIN = 30                  # margem base
    TOP_MARGIN = MARGIN * 2      # em cima é o dobro (60 px)

    LEFT   = MARGIN
    RIGHT  = window.WIDTH  - MARGIN
    TOP    = TOP_MARGIN
    BOTTOM = window.HEIGHT - MARGIN

class speed:
    PLAYER = 6

    ENEMY_X = 0 #3
    ENEMY_Y = 16

class player:
    START_LIVES = 3
    COOLDOWN_FRAMES = 20

class enemy_types:
    ANT = {"skin": skin.ENEMY_ANT, "lives": 1}
    FLY = {"skin": skin.ENEMY_FLY, "lives": 2}

class enemy_bullet:
    MIN_COOLDOWN = 90
    MAX_COOLDOWN = 620

class bullet_type:
    POO = {"skin": skin.POO, "speed": +8} # desce
    NAPKIN = {"skin": skin.NAPKIN, "speed": -14} # sobe

class formation:
    COLS = 1 # 10
    GAP_X = 80
    GAP_Y = 70
    START_X = boundry.LEFT + 20
    START_Y = boundry.TOP + 20

    NUM_FLIES = 1 #2
    NUM_ANTS  = 1 #3

class direction:
    LEFT = 1
    RIGHT = 2
