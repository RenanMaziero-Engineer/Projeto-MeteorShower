import pygame
from pygame.font import Font 
from pygame import Surface, Rect

from code.Const import C_CYAN, C_RED, C_WHITE, MENU_OPTION, W_HEIGHT, W_WIDTH, C_BLUE
class Menu: 
    def __init__(self, window):
        self.window = window
        self.surf = pygame.image.load('./assets/MenuBg1.png')
        self.rect = self.surf.get_rect(left=0, top=0)
        
    def run(self):
        menu_option = 0
        # load and play music in Game.
        pygame.mixer_music.load('./assets/soundBg.mp3')
        pygame.mixer_music.play(-1)
        pygame.display.flip()
        #loop window.
        while True:
            # draw images in window.
            self.window.blit(source=self.surf, dest=self.rect)
            # write texts in window.
            self.menu_text(50, 'MeteorShower', C_WHITE, ((W_WIDTH / 2), 80))
            
            for i in range(len(MENU_OPTION)):
                if i == menu_option:
                    self.menu_text(40, MENU_OPTION[i], C_CYAN, ((W_WIDTH / 2), 200 + 40 * i))
                else: 
                    self.menu_text(40, MENU_OPTION[i], C_BLUE, ((W_WIDTH / 2), 200 + 40 * i))
            self.menu_text(9, 'Renan Maziero RU: 4691724', C_RED, (65, W_HEIGHT - 7))
            # command game quit.
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_DOWN:
                       if menu_option < len(MENU_OPTION) - 1:
                           menu_option += 1
                       else: 
                           menu_option = 0
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                       if menu_option > 0:
                           menu_option -= 1
                       else: 
                           menu_option = len(MENU_OPTION) - 1
                    if event.key == pygame.K_RETURN:
                        return MENU_OPTION[menu_option] 
                    
            # display window. 
            pygame.display.flip()        
    
    # builder text.               
    def menu_text(self, text_size: int, text: str, text_color: tuple, text_center_pos: tuple):
        text_font: Font = pygame.font.SysFont(name="Lucida Sans Typewriter", size=text_size)
        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_rect: Rect = text_surf.get_rect(center=text_center_pos)
        self.window.blit(source=text_surf, dest=text_rect)