import pygame.key
from code.Const import W_HEIGHT, W_WIDTH
from code.Entity import Entity


class Player(Entity):
    def __init__(self, name, position: tuple):
        super().__init__(name, position)
        
    def move(self):
        # commands for move Player.
        pressed_key = pygame.key.get_pressed()
        # button UP.
        if pressed_key[pygame.K_UP] and self.rect.top > 0:
            self.rect.centery -= 5
        # button DOWN.
        if pressed_key[pygame.K_DOWN] and self.rect.bottom < W_HEIGHT:
            self.rect.centery += 5
        # button LEFT.
        if pressed_key[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.centerx -= 3
        # button RIGHT.
        if pressed_key[pygame.K_RIGHT] and self.rect.right < W_WIDTH:
            self.rect.centerx += 4            