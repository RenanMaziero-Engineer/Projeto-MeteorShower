import pygame

# c 
C_RED = (255, 0, 0)
C_WHITE = (255, 255, 255)
C_BLUE = (0, 0, 139)
C_CYAN = (0, 255, 255)

# e
EVENT_METEOR = pygame.USEREVENT + 1
EVENT_TIME = pygame.USEREVENT + 2
ENTITY_HEALTH ={ 
    'Player': 400,
    'Meteor1': 999,
    'Meteor2': 999,
    'skyy0': 999,
    'skyy1': 999,
    'skyy2': 999
}

ENTITY_DAMAGE ={ 
    'Player': 0,
    'Meteor1': 0.5,
    'Meteor2': 2,
    'skyy0': 0,
    'skyy1': 0,
    'skyy2': 0
}

# m 
MENU_OPTION = ('Play',
               'Exit')

METEOR_SPEED = {'Meteor1': 6,
                'Meteor2': 7}

# t
TIME_STEP = 1

# w
W_WIDTH = 650
W_HEIGHT = 420