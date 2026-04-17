from __builtins__ import *
import fert
import navig
import planting

#set_world_size(4)


def main2():
 while True:
  def do_xy(x, y):  
    if can_harvest():
      planting.clear_companion_plant()     
      harvest()
 
    preff = planting.get_preffered_plant_type(x, y)
    planting.plant2(preff)
    fert.handle_fert()
    planting.update_companion_plant()       
    
    if get_water() < random():
      use_item(Items.Water)
 
 
  navig.iter_xy(get_world_size(), get_world_size(), do_xy)    


navig.multi_drones(main2)