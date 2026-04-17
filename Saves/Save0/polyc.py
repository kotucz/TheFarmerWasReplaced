from __builtins__ import *
import fert
import navig
import planting





def polyc():
    while True:
        companion = get_companion()
        if companion != None:
            plant_type, (x, y) = companion
        else:
            planting.plant_random_polyc()
            continue

        if (get_water() < 0.5):
            use_item(Items.Water)
        
        quick_print((get_pos_x(), get_pos_y()), " ", plant_type, " ", (x, y))

        navig.go_to_short(x, y)

        if not planting.plant2(plant_type):
            # do_a_flip()
            navig.moven(East, 5)




# set_world_size(8)

navig.multi_drones(polyc)

