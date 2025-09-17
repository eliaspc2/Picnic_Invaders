import pygame
from pygame.locals import *
from pygame.pixelcopy import surface_to_array
from configs import *
from enemy import *
from player import *
import sys


def draw_play_frame():
    surface.blit(interface.RELVA, [0, 0]) # fundo estático

    player.draw(surface)
    player.draw_bullets(surface, enemies)

    for enemy in enemies:
        enemy.draw(surface)
        enemy.draw_bullet(surface)

    draw_lives()

def draw_lives():
    spacing = 10
    x = spacing
    y = spacing
    for i in range(player.get_lives()):
        surface.blit(interface.LIFE, (x, y))
        x += interface.LIFE.get_width() + spacing

def update_frames():
    for enemy in enemies:
        if not enemy.update(player):
            enemies.remove(enemy)
            continue
        enemy.update_bullet(player, len(enemies))

def splash_screen():
    audio.GAME_END.stop()
    audio.SPLASH.play(loops=-1)
    while True:
        dt = clock.tick(window.FPS) / 1000.0

        # Eventos (teclado/rato/fechar janela - sair do splash)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit(0)
            if event.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN):
                return

        # Desenho do splash
        surface.blit(interface.BACKGROUND, [0, 0])  # fundo estático
        surface.blit(interface.FRUIT_BASKET, [700, 450])
        surface.blit(interface.SPLASH_SCREEN, [window.WIDTH / 2 - 200, window.HEIGHT / 2 - 200])

        # Atualizar ecrã
        pygame.display.update()

def play_screen():
    audio.SPLASH.stop()
    audio.AMBIENCE.play(loops=-1)
    while True:
        # dt = tempo desde o último frame (em segundos) → útil para movimentos/timers
        dt = clock.tick(window.FPS) / 1000.0

        # Eventos (teclado/rato/fechar janela)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit(0)

        key_pressed = pygame.key.get_pressed()
        if key_pressed[pygame.K_d] or key_pressed[pygame.K_RIGHT]:
            player.move(direction.RIGHT)
        elif key_pressed[pygame.K_a] or key_pressed[pygame.K_LEFT]:
            player.move(direction.LEFT)

        if key_pressed[pygame.K_SPACE]:
            player.fire()

        update_frames()

        if player.get_lives() <= 0 or not enemies:
            return

        draw_play_frame() # Desenho do frame

        pygame.display.update()

def game_over():
    audio.AMBIENCE.stop()
    audio.GAME_END.play()
    cool_down = 60
    while True:
        dt = clock.tick(window.FPS) / 1000.0

        if cool_down > 0:
            cool_down -= 1

        # Eventos (teclado/rato/fechar janela - sair do splash)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit(0)
            if cool_down == 0 and event.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN):
                return
        # Desenho do splash
        surface.blit(interface.BACKGROUND, [0, 0])  # fundo estático
        if not player.get_lives():
            surface.blit(interface.GAMEOVER, [window.WIDTH / 2 - 200, window.HEIGHT / 2 - 200])
        else:
            surface.blit(interface.FRUIT_BASKET, [700, 450])
            surface.blit(interface.GAMEWIN, [window.WIDTH / 2 - 200, window.HEIGHT / 2 - 200])

        # Atualizar ecrã
        pygame.display.update()


pygame.init()

# Janela do jogo
surface = pygame.display.set_mode([window.WIDTH, window.HEIGHT])
pygame.display.set_caption(window.TITLE)
pygame.display.set_icon(window.ICON)

clock = pygame.time.Clock()

while True:
    # Splash screen
    splash_screen()

    # inicializar personagens:
    player = Player()
    enemies = Enemy.create_group()

    # Loop principal do jogo
    play_screen()
    game_over()