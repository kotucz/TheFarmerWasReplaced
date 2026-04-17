from __builtins__ import *
import navig


def grow_cacti():
    # for y in range(miny, maxy):
    #   for x in range(minx, maxx):
    def grow(x, y):
        # x = get_pos_x()
        # y = get_pos_y()
        if get_ground_type() == Grounds.Grassland:
            till()
        #      if ((x == 2*pump_size - 1 and y == pump_size - 1)) and can_harvest():
        #        harvest()
        if get_entity_type() != Entities.Cactus:
            harvest()
            plant(Entities.Cactus)
        # move(East)

    # move(North)
    # navig.iter_xy(get_world_size(), get_world_size(), grow)
    navig.iter_xy_multi(grow)



def sort_cacti_x_reverse():
    while get_pos_x() > 0:
        sm = measure()
        se = measure(East)
        if (sm != None and se != None and sm < se):
            swap(East)
        move(West)


def sort_cacti_y_reverse():
    while get_pos_y() > 0:
        sm = measure()
        sn = measure(North)
        if (sm != None and sn != None and sm < sn):
            swap(North)
        move(South)


def sort_cacti_bubble_x(miny, maxy):
    change_hat(Hats.Green_Hat)

    size = get_world_size()

    was_swap = True
    while was_swap:
        was_swap = False
        for y in range(miny, maxy):
            navig.go_to_short(0, y)
            for x in range(0, size - 1):

                sm = measure()
                se = measure(East)
                if (sm != None and se != None and sm < se):
                    swap(East)
                    was_swap = True

                move(East)
            sort_cacti_x_reverse()
            move(North)

def sort_cacti_bubble_y(minx, maxx):
    change_hat(Hats.Purple_Hat)

    size = get_world_size()

    was_swap = True
    while was_swap:
        was_swap = False
        for x in range(minx, maxx):
            navig.go_to_short(x, 0)
            for y in range(0, size - 1):
                sm = measure()
                sn = measure(North)
                if (sm != None and sn != None and sm < sn):
                    swap(North)
                    was_swap = True

                move(North)
            sort_cacti_y_reverse()
            move(East)

def sort_cacti_multi():
    size = get_world_size()
    drones = max_drones()/2

    span = size/drones

    for d in range(drones):
        spawn_drone(sort_cacti_bubble_x, d*span, (d+1)*span)
#    sort_cacti_bubble_x, d * span, (d + 1) * span

    for d in range(drones-1):
        spawn_drone(sort_cacti_bubble_y, d*span, (d+1)*span)

    change_hat(Hats.Traffic_Cone)
    sort_cacti_bubble_y((drones-1)*span, (drones)*span)



# run main
grow_cacti()

sort_cacti_multi()

sort_cacti_multi()

