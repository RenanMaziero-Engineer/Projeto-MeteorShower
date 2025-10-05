import random
import sys
from pygame.font import Font
from pygame import Surface, Rect
import pygame
from code.Const import C_CYAN, C_RED, C_WHITE, EVENT_METEOR, EVENT_TIME, TIME_STEP, W_HEIGHT, W_WIDTH
from code.Entity import Entity
from code.EntityFactory import EntityFactory
from code.EntityMediator import EntityMediator
from code.Player import Player


class Level:
    def __init__(self, window, name):
        self.window = window
        self.name = name
        self.game_mode = 'Play'
        self.entity_list: list[Entity] = []
        self.entity_list.extend(EntityFactory.get_entity('skyy'))
        self.entity_list.append(EntityFactory.get_entity('Player'))
        # level time.
        self.time = 0
        # spawn Meteor.
        pygame.time.set_timer(EVENT_METEOR, 1700)
        # set time.
        pygame.time.set_timer(EVENT_TIME, TIME_STEP )
     
    def run(self,):
        # load and play music in Game.
        pygame.mixer_music.load('./assets/soundLv.mp3')
        pygame.mixer_music.play(-1)
        clock = pygame.time.Clock()
        # window loop.
        while True:
            # set FPS.
            clock.tick(60)
            # load entitys in window.
            for ent in self.entity_list:
                self.window.blit(source=ent.surf, dest=ent.rect)
                ent.move()
                if ent.name == 'Player':
                    self.level_text(14, f'Health: {ent.health}', C_CYAN, (10, 25))    
            # command game quit.
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                # generator Meteors.
                if event.type == EVENT_METEOR:
                    choice = random.choice(('Meteor1', 'Meteor2'))
                    self.entity_list.append(EntityFactory.get_entity(choice))
                # add +1 secund in time.
                if event.type == EVENT_TIME:
                    self.time += TIME_STEP
                # if Player dead the game reset for Menu.   
                found_player = False
                for ent in self.entity_list:
                    if isinstance(ent, Player):
                        found_player = True
                if not found_player:
                    return False
            # draw texts in window.
            self.level_text(9, 'Renan Maziero RU: 4691724', C_RED, (W_WIDTH - 130, 5))    
            self.level_text(14, f'fps: {clock.get_fps():.0f}', C_WHITE, (10, W_HEIGHT - 35))
            self.level_text(14, f'{self.name} - Time: {self.time / 1000:.1f}s', C_WHITE, (10, 5))
            
            pygame.display.flip()
            
            EntityMediator.verify_colision(entity_list=self.entity_list)
            EntityMediator.verify_health(entity_list=self.entity_list)
           
    # text building function.
    def level_text(self, text_size: int, text: str, text_color: tuple, text_pos: tuple):
        text_font: Font = pygame.font.SysFont(name="Lucida Sans Typewriter", size=text_size)
        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_rect: Rect = text_surf.get_rect(left=text_pos[0], top=text_pos[1])
        self.window.blit(source=text_surf, dest=text_rect)        