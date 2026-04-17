import pathf

set_world_size(6)

dist = pathf.find_dist(3, 3)

pathf.go_shortest_dist(get_pos_x(), get_pos_y(), dist)