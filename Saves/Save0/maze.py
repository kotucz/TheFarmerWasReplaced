from __builtins__ import *
import navig

# explored = set()

def spray_ws():
    substance = get_world_size() * 2 ** (num_unlocked(Unlocks.Mazes) - 1)
    use_item(Items.Weird_Substance, substance)

def create_maze():
    #    global explored
    plant(Entities.Bush)

    spray_ws()
    # substance = get_world_size() * 2 ** (num_unlocked(Unlocks.Mazes) - 1)
    # use_item(Items.Weird_Substance, substance)
    # explored = set()


dirs = [East, North, West, South]


def solve_maze(dir):

    change_hat(Hats.Tree_Hat)

    #    dir = 0
    #    while get_entity_type() != Entities.Treasure
    while get_entity_type() == Entities.Hedge:
        if move(dirs[dir % 4]):
            dir = (dir - 1)
        else:
            dir = dir + 1

    harvest()

def solve_maze_hand(dir, hand):

    change_hat(Hats.Tree_Hat)

    tick = 0

    #    dir = 0
    #    while get_entity_type() != Entities.Treasure
    while get_entity_type() == Entities.Hedge:
        if move(dirs[dir % 4]):
            dir = (dir - hand)
        else:
            dir = dir + hand
        # quick_print(get_water())
        # if (get_water() < 0.5):
        #     use_item(Items.Water)
        # tick += 1
        # if (tick % 250 == 0):

        if (random() < 0.005):
            if not (spawn_drone(solve_maze_hand, dir, -hand)):
                hand *= -1


    #use_item(Items.Weird_Substance)
    substance = get_world_size() * 2 ** (num_unlocked(Unlocks.Mazes) - 1)
    use_item(Items.Weird_Substance, substance)
    # harvest()


def solve_maze2(dir, explored):
    change_hat(Hats.Green_Hat)
    move(dirs[dir % 4])
    #    global explored
    #    dir = 0
    #    while get_entity_type() != Entities.Treasure
    while get_entity_type() == Entities.Hedge:
        x = get_pos_x()
        y = get_pos_y()
        if can_move(dirs[dir % 4]):
            if ((x, y, dir % 4) in explored):
                #              do_a_flip()
                return
            explored.add((x, y, (dir) % 4))
            if (can_move(dirs[(dir + 1) % 4])):
                exp2 = set(explored)
                exp2.add((x, y, (dir + 1) % 4))
                if (spawn_drone(solve_maze2, dir, exp2)):
                    change_hat(Hats.Brown_Hat)
                    dir += 1

            explored.add((x, y, (dir) % 4))
            move(dirs[dir % 4])
            dir = (dir - 1)
        else:
            dir = dir + 1

    harvest()
    # use_item(Items.Weird_Substance)

oppdir = {
    East: West,
    North: South,
    West: East,
    South: North,
}

def search_maze_dfs(explored):
    if (get_entity_type() == Entities.Treasure):
        # harvest()
        spray_ws()
        spawn_drone(search_maze_dfs, set()) # stack overflow

    pos = (get_pos_x(), get_pos_y())
    if (pos in explored):
        return
    explored.add(pos)
    for d in dirs:
        pos2 = navig.movev(get_pos_x(), get_pos_y(), d)
        if (can_move(d) and pos2 not in explored):
            change_hat(Hats.Green_Hat)
            move(d)
            search_maze_dfs(explored)
            change_hat(Hats.Purple_Hat)
            move(oppdir[d])
            # second chance when backtracking
            if (get_entity_type() == Entities.Treasure):
                # harvest()
                spray_ws()
                spawn_drone(search_maze_dfs, set())  # stack overflow



# divide at impera
# 1. map maze to create loop
# 2. divide loop into same size segments for patrol
# 3. spawn drones to patrol each segment
def solve_maze_dei():

    loop = []

    change_hat(Hats.Traffic_Cone)

    x0 = get_pos_x()
    y0 = get_pos_y()

    dir = 0
    #    while get_entity_type() != Entities.Treasure
    while True:
        d = dirs[dir % 4]
        if can_move(d):
            if x0 == get_pos_x() and y0 == get_pos_y() and 0 < len(loop) and d == loop[0]:
                break
            loop.append(d)
            move(d)
            dir = (dir - 1)
        else:
            dir = dir + 1

    # replay

    change_hat(Hats.Straw_Hat)

    llen = len(loop)
    print(llen)

    # repeat check
    # for d in loop:
    #     move(d)

    def patrol(a, b):
        quick_print("patrol ", a, " -> ", b)

        # offset
        for s in range(0, a):
            # quick_print("offset ", s, " ", loop[s])
            move(loop[s % llen])

        while get_entity_type() == Entities.Hedge:
            # there
            for t in range(a, b):
                # quick_print("there ", t, " ", loop[t])
                move(loop[t % llen])
                if (get_entity_type() == Entities.Treasure):
                    # harvest()
                    spray_ws()

            # back
            for r in range(b, a, -1):
                # quick_print("back ", r, " " , oppdir[loop[r - 1]])
                move(oppdir[loop[(r - 1) % llen]])
                if (get_entity_type() == Entities.Treasure):
                    # harvest()
                    spray_ws()

    # patrol check
    # set_execution_speed(1)
    # patrol(5, 10)

    drons = max_drones()
    quick_print("max drones ", drons)
    span = 1+ (llen//drons)
    quick_print("span ", span)

    for dr in range(1, drons):
        spawn_drone(patrol, (dr*span), ((dr+1)*span))
    patrol(0, span)

