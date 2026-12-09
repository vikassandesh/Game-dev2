import pygame
import pgzrun
import random

'''v = u + at
    s = ut + 1/2at²
    v² = u² + 2as
'''

TITLE = "Flappy Ball"
WIDTH = 800
HEIGHT = 800

R = random.randint(0,255)
G = random.randint(0,255)
B = random.randint(0,255)

COLOR = R,G,B
GRAVITY = 2000.0  #pixels/sec


class Ball():
    def __init__(self,initial_x,initial_y):
        self.x = initial_x
        self.y = initial_y
        self.vx = 200
        self.vy = 0
        self.radius = 70
        
        
    def draw(self):
        pos = (self.x, self.y)
        screen.draw.filled_circle(pos, self.radius, COLOR)
        
        
    
#creating an object
ball = Ball(50,100)

def draw():
    screen.clear()
    ball.draw()
    
    
def update(dt):
    uy = ball.vy
    ball.vy += GRAVITY * dt        #v = at
    ball.y += (uy + ball.vy) * 0.5 * dt 
    if ball.y > HEIGHT - ball.radius:
        ball.y = HEIGHT - ball.radius
        ball.vy = -ball.vy * 0.9        
        
        '''-ball.vy will invert the vertical velosity making the ball move up
            after hitting the bottom/ground ball loses 0.9 energy in the bounce
            unless u press the space button'''
        ball.x += ball.vx * dt
        if ball.x > WIDTH - ball.radius or ball.x < ball.radius:
            ball.vx = -ball.vx


def on_key_down(key):
    if key ==keys.SPACE:
        ball.vy = -900    #this decides how much the ball moves up
    


pgzrun.go()
