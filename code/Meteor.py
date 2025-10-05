import pygame

from code.Const import METEOR_SPEED
from code.Entity import Entity

class Meteor(Entity):
    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)
       
       
    def move(self):
        # Meteor speed.
        self.rect.centerx -= METEOR_SPEED[self.name]        