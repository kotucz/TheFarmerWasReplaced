import cacts
import fert
import planting

# clear()
change_hat(Hats.Brown_Hat)

while True:
  for i in range(get_world_size()):    
    x = get_pos_x()
    y = get_pos_y()    
    pump_size = planting.pump_size
    if (x < pump_size) and (y < pump_size):        
      # pumpkin  
      change_hat(Hats.Pumpkin_Hat)
      if get_ground_type() == Grounds.Grassland:
        till()  
      if ((x == pump_size - 1 and y == pump_size - 1)) and can_harvest():
        harvest()
      if get_entity_type() != Entities.Pumpkin:
        harvest()
        plant(Entities.Pumpkin)          
    elif (y < pump_size):
      # cacti
      change_hat(Hats.Cactus_Hat)
      cacts.grow_cacti()      
    else: 
        change_hat(Hats.Brown_Hat)
        if can_harvest():
          harvest()
        else:
          use_item(Items.Water)  
#        if (x % 3 == 0):
#          if (y % 2 == 1):  
#            plant(Entities.Tree)        
#          else:  
#            plant(Entities.Bush)    
        preff = planting.get_preffered_plant_type(x, y)
        planting.plant2(preff)
        fert.handle_fert()
        planting.update_companion_plant()    
        #elif (x % 3 == 1):
        #  if get_ground_type() == Grounds.Grassland:
        #    till()
        #  plant(Entities.Carrot)  
#    update_companion_plant()      
    move(East)  
    
  move(North)        
# do_a_flip()