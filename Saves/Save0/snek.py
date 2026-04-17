from __builtins__ import *
import pathf
import navig

dirs = [East, North, West, South]
dir = 0


def play_snek_zigzag():
    change_hat(Hats.Dinosaur_Hat)

    size = get_world_size()

    while get_entity_type() == Entities.Apple:
        next_x, next_y = measure()
        # print("Next:", next_x, ",", next_y)

        x = get_pos_x()
        y = get_pos_y()

        while (x != next_x or y != next_y):
            # if (x == 0) and (y < next_y):
            if (y == 0) and 0 < x:
                move(West)
            elif (x % 2 == 0):
                if (y == size - 1):
                    move(East)
                else:
                    move(North)
            else:
                if (y == 1) and x < size - 1:
                    move(East)
                else:
                    move(South)
                # break
            x = get_pos_x()
            y = get_pos_y()

    # change_hat(Hats.Brown_Hat)


# return true if there is no more tail to the right
def tail_left(x, tail, tail_end):
    size = get_world_size()
    # no more opti, when tail too long
    # return False
    # if (len(tail) - tail_end > size * size * 0.25):
    if (len(tail) - tail_end > 128):
        return False
    for i in range(tail_end, len(tail)):
        if (tail[i][0] > x):
            return False
    return True


# optimized taking shortcuts
def play_snek_zigzag2():
    change_hat(Hats.Dinosaur_Hat)

    size = get_world_size()

    tail = [(get_pos_x(), get_pos_y())]
    tail_end = 0

    while get_entity_type() == Entities.Apple:
        next_x, next_y = measure()
        # print("Next:", next_x, ",", next_y)
        tlen = len(tail) - tail_end
        quick_print(tlen, get_tick_count())

        x = get_pos_x()
        y = get_pos_y()

        while (x != next_x or y != next_y):
            tx, ty = tail[tail_end]

            # quick_print("tail ", x, ",", y)

            # if (x == 0) and (y < next_y):
            if (y == 0) and 0 < x:
                move(West)
            # elif (y == next_y and x < next_x and (tx <= x or next_x < tx) and can_move(East)):
            # disable shortcut if len > half size
            elif (y == next_y and x < next_x and (tlen < size * size / 2) and (
                    tail_left(x, tail, tail_end) or next_x < tx) and can_move(East)):
                move(East)
            elif (x % 2 == 0):
                if (y == size - 1):
                    move(East)
                else:
                    if not move(North):
                        do_a_flip()
                        move(East)
            else:
                # if (can_move(South) and (tx < next_x) and (next_x < x)):
                if (can_move(South) and (next_x < x)):
                    move(South)
                elif (y == 1) and x < size - 1:
                    move(East)
                else:
                    if not move(South):
                        do_a_flip()
                        move(East)
                # break

            nx = get_pos_x()
            ny = get_pos_y()

            if (nx == x and ny == y):
                return  # cant move

            x = get_pos_x()
            y = get_pos_y()

            tail.append((x, y))
            tail_end += 1

        # eaten -> longer
        tail_end -= 1

    # change_hat(Hats.Brown_Hat)


def play_snek2():
    change_hat(Hats.Dinosaur_Hat)

    tail = [(get_pos_x(), get_pos_y())]
    tail_end = 0

    while get_entity_type() == Entities.Apple:
        next_x, next_y = measure()
        print("Next:", next_x, ",", next_y)
        #    while not navig.go_to(next_x, next_y):
        #      if can_move(dirs[dir % 4]):
        #          move(dirs[dir % 4])
        #          dir -= 1
        #          use_item(Items.Water)
        #      dir += 1
        #    if (not navig.go_to(next_x, next_y)):
        #        return

        blocked = set()
        for i in range(tail_end, len(tail) - 1):
            blocked.add(tail[i])

        dist = pathf.find_dist(next_x, next_y, blocked)
        #    pathf.go_shortest_dist(get_pos_x(), get_pos_y(), dist)
        print("dist ", dist[(get_pos_x(), get_pos_y())])
        while True:
            sd = pathf.get_shortest_dir(get_pos_x(), get_pos_y(), dist)
            if (sd != None):
                move(sd)
                tail.append((get_pos_x(), get_pos_y()))
                tail_end += 1
            else:
                break
        tail_end -= 1

    change_hat(Hats.Brown_Hat)


def play_snek1():
    change_hat(Hats.Dinosaur_Hat)

    while get_entity_type() == Entities.Apple:
        next_x, next_y = measure()
        print("Next:", next_x, ",", next_y)
        navig.go_to(next_x, next_y)
    #      if can_move(dirs[dir % 4]):
    #          move(dirs[dir % 4])
    #          dir -= 1
    #          use_item(Items.Water)
    #      dir += 1
    #    if (not navig.go_to(next_x, next_y)):
    #        return

    change_hat(Hats.Brown_Hat)
