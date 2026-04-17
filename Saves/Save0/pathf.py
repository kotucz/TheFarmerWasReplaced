from __builtins__ import *
#blocked = set()

#bounds = get_world_size()
bounds = 3

dirs = [East, North, West, South]   
dx = [1, 0, -1, 0]
dy = [0, 1, 0, -1]

def find_dist(tx, ty, blocked):
    dist = {(tx, ty): 0}
    
    queue = [(tx, ty)] 
    
    i = 0
    
#    while len(queue) > 0:           
    while i < len(queue):           
#        x, y = queue.pop(0)
        x, y = queue.pop(i)
        d = dist[(x, y)]
        for dir in range(0, 4):
            nx = x+dx[dir]  
            ny = y+dy[dir]   
            if (nx < 0 or ny < 0 or bounds <= nx or bounds <= ny):
              continue
            if ((nx, ny) in blocked):
              continue  
            if (not (nx, ny) in dist):
                dist[(nx, ny)] = d + 1
                queue.append((nx, ny))
        i += 1         
          
    return dist
     

def get_shortest_dir(x, y, dist):
     if (dist[(x, y)] > 0):
       for dir in range(0, 4):
            nx = x+dx[dir]  
            ny = y+dy[dir]   
            if ((nx, ny) in dist and dist[(nx, ny)] < dist[(x, y)] and can_move(dirs[dir])):
                return dirs[dir]
       return None    
     
def go_shortest_dist(x, y, dist):
   while (dist[(x, y)] > 0):
       for dir in range(0, 4):
            nx = x+dx[dir]  
            ny = y+dy[dir]   
            if ((nx, ny) in dist and dist[(nx, ny)] < dist[(x, y)]):
                move(dirs[dir])
                x = get_pos_x()
                y = get_pos_y()







