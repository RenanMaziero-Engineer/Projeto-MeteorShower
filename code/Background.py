import pygame
from code.Const import W_WIDTH
from code.Entity import Entity


class Background(Entity):
    def __init__(self, name, position: tuple):
        super().__init__(name, position)
        
    def move(self):    
        self.rect.centerx -= 12
        if self.rect.right <= 0:
            self.rect.left = W_WIDTH