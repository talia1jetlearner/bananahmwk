import pgzrun
from time import time
import random

WIDTH= 800
HEIGHT= 600

bananas= []
lines= []
next_bananas= 0
start_time= 0
end_time= 0
total_time= 0
no_bananas= 8


def create_bananas():
    global start_time
    for i in range(0,no_bananas):
        banana= Actor('bananas')
        banana.pos= random.randint(40,WIDTH-40),random.randint(40,HEIGHT-40)
        bananas.append(banana)
    start_time=time()

def draw():
    global total_time
    screen.blit('bg',(0,0))
    no= 1
    for i in bananas:
        screen.draw.text(str(no),(i.pos[0],i.pos[1]+20))
        i.draw()
        no+=1
    for i in lines:
        screen.draw.line(i[0],i[1],"white")
    
    if next_bananas < no_bananas:
        total_time= time()-start_time
        screen.draw.text(str(round(total_time,1)),(10,10),fontsize=30)
          
    if total_time>=15:
        screen.draw.text("GAMEOVER",(300,300),fontsize=80)    
        
            
    else:
        screen.draw.text(str(round(total_time,1)),(10,10),fontsize=30)
        
    

    

def update():
    pass

def on_mouse_down(pos):
    global next_bananas, lines
    if next_bananas < no_bananas:
        if bananas[next_bananas].collidepoint(pos):
            if next_bananas:
                lines.append((bananas[next_bananas-1].pos, bananas[next_bananas].pos))
            next_bananas+=1
        else:
            lines=[]
            next_bananas=0
create_bananas()
pgzrun.go()
        