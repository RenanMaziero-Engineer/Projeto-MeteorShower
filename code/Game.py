import pygame
from code.Const import MENU_OPTION, W_WIDTH, W_HEIGHT
from code.Menu import Menu
from code.Level import Level

class Game: 
    def __init__(self):
       pygame.init()
       # Start window.
       self.window = pygame.display.set_mode(size=(W_WIDTH, W_HEIGHT))

    def run(self):
        # loop window.
        while True:
            # start Menu.
            menu = Menu(self.window)
            menu_return = menu.run()
            # start level.
            if menu_return == MENU_OPTION[0]:
                level = Level(self.window, 'level')
                level.run()
            # Game quit
            elif MENU_OPTION[1]:   
                pygame.quit()
                quit()
                
            # command game quit.
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()        