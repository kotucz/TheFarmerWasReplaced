from __builtins__ import *
import navig


def farm_mega_pumpkin():

    size = get_world_size()

    checklist = []

    def check_pump(x, y):

        if get_ground_type() == Grounds.Grassland:
            till()
        if get_entity_type() != Entities.Pumpkin:
            harvest()
            plant(Entities.Pumpkin)
            checklist.append((x, y))

    #      use_item(Items.Water)

    navig.iter_xy(size, size, check_pump)


    # def check_pumpkins():
    # global checklist

    check = 0
    while (check < len(checklist)):
        x, y = checklist[check]
        navig.go_to_short(x, y)
        if (not can_harvest()):
            if (get_entity_type() == Entities.Dead_Pumpkin):
                plant(Entities.Pumpkin)
            use_item(Items.Water)
            checklist.append((x, y))
        check += 1

    harvest()


def farm_mega_pumpkin_multi():
    
    size = get_world_size()

    change_hat(Hats.Pumpkin_Hat)

    def pump_drone():
        checklist = []

        def check_pump(x, y):
            global checklist
            if get_ground_type() == Grounds.Grassland:
                till()
            if get_entity_type() != Entities.Pumpkin:
                harvest()
                plant(Entities.Pumpkin)
                checklist.append((x, y))

        #      use_item(Items.Water)

        navig.iter_xy_single(check_pump)


        # def check_pumpkins():
        # global checklist

        check = 0
        while (check < len(checklist)):
            x, y = checklist[check]
            navig.go_to_short(x, y)
            if (not can_harvest()):
                if (get_entity_type() == Entities.Dead_Pumpkin):
                    plant(Entities.Pumpkin)
                use_item(Items.Water)
                checklist.append((x, y))
            check += 1

        # print(num_drones())
        # if (num_drones() == 1):
        #     harvest()

    navig.multi_drones_wait (pump_drone)
    # for _ in range(10):
    do_a_flip()
    harvest()
