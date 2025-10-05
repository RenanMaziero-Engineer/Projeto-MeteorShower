
import random
from code.Background import Background
from code.Const import W_HEIGHT, W_WIDTH 
from code.Meteor import Meteor
from code.Player import Player


class EntityFactory:
    
   @staticmethod
   def get_entity(entity_name: str):
       match entity_name:
        case 'skyy':
            list_bg = []
            for i in range(3):
                list_bg.append(Background(f'skyy{i}', (0,0)))
                list_bg.append(Background(f'skyy{i}', (W_WIDTH,0)))
            return list_bg
        case 'Player':
           return Player('Player', (10, W_HEIGHT / 2))
        case 'Meteor1':
           return Meteor('Meteor1', (W_WIDTH + 10, random.randint(35, W_HEIGHT - 110)))
        case 'Meteor2':
           return Meteor('Meteor2', (W_WIDTH + 10, random.randint(35, W_HEIGHT - 160)))