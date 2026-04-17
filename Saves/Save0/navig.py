from __builtins__ import *


def moven(direction, n):
    for _ in range(n):
        move(direction)

# virtual move
def movev(x, y, direction):
    if direction == East:
        return (x + 1, y)
    elif direction == North:
        return (x, y + 1)
    elif direction == West:
        return (x - 1, y)
    else:  # direction == South:
        return (x, y - 1)


def go_to(tox, toy):
    while True:
        x = get_pos_x()
        y = get_pos_y()

        # if can_harvest():
        #   harvest()

        #      print("At ", x, " ,", y)

        if (x == tox and y == toy):
            return True
        elif x < tox:
            if not move(East):
                return False
        elif x > tox:
            if not move(West):
                return False
        if y < toy:
            if not move(North):
                return False
        elif y > toy:
            if not move(South):
                return False


def go_to_short(tox, toy):
    size = get_world_size()

    while True:
        x = get_pos_x()
        y = get_pos_y()

        # if can_harvest():
        #   harvest()

        #      print("At ", x, " ,", y)

        if (x == tox):
            if (y == toy):
                return True
            elif (toy - y) % size < size / 2:
                move(North)
            else:
                move(South)
        elif (tox - x) % size < size / 2:
            move(East)
        else:
            move(West)


def iter_xy(width, height, on_each):
    for y in range(0, height):
        for x in range(0, width):
            on_each(x, y)
            move(East)
        move(North)


def iter_xy_single(on_each):
    size = get_world_size()
    drones = max_drones()

    for yy in range(0, size / drones):
        for x in range(0, size):
            on_each(x, get_pos_y())
            move(East)
        move(North)
    move(South)


def iter_xy_multi(on_each):
    size = get_world_size()
    drones = max_drones()

    # print("Max drones: ",drones)
    def iter_drone():
        global on_each
        for y in range(0, size / drones):
            for x in range(0, size):
                on_each(x, y)
                move(East)
            move(North)

    for d in range(drones - 1):
        spawn_drone(iter_drone)
        for _ in range(size / drones):
            move(North)
    iter_drone()


def multi_drones(iter_drone):
    size = get_world_size()
    drones = max_drones()

    for _ in range(drones - 1):
        spawn_drone(iter_drone)
        for _ in range(size / drones):
            move(North)
    iter_drone()


def multi_drones_wait(iter_drone):
    size = get_world_size()
    drones = max_drones()
    active = set()

    for _ in range(drones - 1):
        active.add(spawn_drone(iter_drone))
        for _ in range(size / drones):
            move(North)
    iter_drone()

    for a in active:
        wait_for(a)
