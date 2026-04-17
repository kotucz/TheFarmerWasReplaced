from __builtins__ import *
import navig
import util

preffered_plant_type = {(0, 0): Entities.Pumpkin}

def plant_random_polyc():
        rand = [Entities.Bush, Entities.Carrot, Entities.Grass, Entities.Tree]
#    if (preff != Notnihg)
        plant2(util.random_elem(rand))


def get_preffered_plant_type(x, y):
    x, y = get_pos_x(), get_pos_y()
#    entity_dict = {(x,y):get_entity_type()}

    if ((x, y) in preffered_plant_type):
        preff = preffered_plant_type[(x, y)]    
#        quick_print("Preff: ", preff, " at", x, ",", y)
        return preff
    else:
#        return Entities.Sunflower
        rand = [Entities.Bush, Entities.Carrot, Entities.Grass, Entities.Sunflower, Entities.Tree]
#    if (preff != Notnihg)
        return util.random_elem(rand)
 
def plant2(plant_type):
    if can_harvest():
        harvest()
    req_tilt = plant_type in [Entities.Cactus, Entities.Carrot, Entities.Pumpkin, Entities.Sunflower]
    if (req_tilt != (get_ground_type() != Grounds.Grassland)):
        till()
    return plant(plant_type)
#    preffered_plant_type[(get_pos_x(), get_pos_y())] = get_entity_type()

def update_companion_plant():
    companion = get_companion()
    if companion != None:
        plant_type, (x, y) = companion
        
#        quick_print("Companion:", plant_type, "at", x, ",", y)

        preffered_plant_type[(x, y)] = plant_type
        
def clear_companion_plant():
    companion = get_companion()
    if companion != None:
        plant_type, (x, y) = companion
        
#        quick_print("Companion:", plant_type, "at", x, ",", y)
        if ((x, y) in preffered_plant_type):
          preffered_plant_type.pop((x, y))
        
def plant_companion():
    companion = get_companion()
    if companion != None:
        plant_type, (x, y) = companion
        
#        quick_print("Companion:", plant_type, "at", x, ",", y)

        entity_dict[(get_pos_x(), get_pos_y())] = get_entity_type()
        
        navig.go_to(x, y)
        
        plant2(plant_type)
        plant_companion()

        
      
 