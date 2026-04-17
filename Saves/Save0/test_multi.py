import navig

set_world_size(8)
#set_execution_speed(1)

def wet(x, y):
    if (get_ground_type() == Grounds.Grassland):
        till()    
    if (get_water() < 0.5):
        use_item(Items.Water)  

def cut(x, y):
    if (can_harvest()):
        harvest()  
        
navig.go_to_short(0, 0)       
        
#navig.iter_xy_multi(cut)

while True:
    navig.iter_xy_multi(wet)


