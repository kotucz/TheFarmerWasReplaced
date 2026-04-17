from __builtins__ import *
import navig

def sunrow():
    size = get_world_size()

    # index num petals
    # value num flowers
    petals = []
    for _ in range(16):
        petals.append(0)

    # plant
    for x in range(size):
        if (can_harvest()):
            harvest()
        if (get_ground_type() == Grounds.Grassland):
            till()
        plant(Entities.Sunflower)
        m = measure()
        # quick_print()
        petals[m] += 1
        use_item(Items.Water)
        move(East)

    # print("petals ", petals)

    for p in range(15, -1, -1):
        mp = petals[p]
        # print("cut ", p," ", mp)
        for _ in range(mp):
            m = measure()
            while (m == None or m != p):
                move(East)
                m = measure()
                # print(m)

            harvest()


def multi_sun():
    size = get_world_size()

    # plant
    def plant_sun(x, y):
        if (can_harvest()):
            harvest()
        if (get_ground_type() == Grounds.Grassland):
            till()
        plant(Entities.Sunflower)
        use_item(Items.Water)

    navig.iter_xy_multi(plant_sun)

    # print("petals ", petals)

    for p in range(15, 6, -1):
        quick_print("CUT SIZE ",p)
        # print("cut ", p," ", mp)
        def cut_sun(x, y):
            m = measure()
            if (m != None and m == p):
                harvest()
                quick_print(m)

        navig.iter_xy_multi(cut_sun)
            
           
