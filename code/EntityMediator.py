
from code.Entity import Entity
from code.Meteor import Meteor
from code.Player import Player


class EntityMediator:
    
    @staticmethod
    def __verify_colision_window(ent: Entity):
       if isinstance(Entity, Meteor):
            if ent.rect.right < 0:
                ent.health = 0
       
    @staticmethod
    def __verify_colision_entity(ent1, ent2):
        valid_collision = False
        
        if isinstance(ent1, Player) and isinstance(ent2, Meteor):
            valid_collision = True
        elif isinstance(ent2, Meteor) and isinstance(ent1, Player):
            valid_collision = True
        
        if valid_collision:
            if (ent1.rect.right >= ent2.rect.left and
                    ent1.rect.left <= ent2.rect.right and
                    ent1.rect.bottom >= ent2.rect.top and
                    ent1.rect.top <= ent2.rect.bottom):
                ent1.health -= ent2.damage
                ent2.health -= ent1.damage
                
    @staticmethod
    def verify_colision(entity_list: list[Entity]):
        for i in range(len(entity_list)):
            entity1 = entity_list[i]
            EntityMediator.__verify_colision_window(entity1)
            for j in range(len(entity_list)):
                entity2 = entity_list[j]
                EntityMediator.__verify_colision_entity(entity1, entity2)
                
    @staticmethod
    def verify_health(entity_list: list[Entity]):
        for ent in entity_list:
            if ent.health <= 0:
                entity_list.remove(ent)