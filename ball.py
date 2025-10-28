from pico2d import *
from game_world import *
class Ball:
    image = None
    def __init__(self,x=400,y=300,v=1):
        if not Ball.image:
            Ball.image = load_image('ball21x21.png')
        self.x,self.y,self.v = x,y,v

    def draw(self):
        self.image.draw(self.x,self.y)

    def update(self):
        self.x += self.v
    def fire_ball(self):
        ball = Ball(self.x, self.y, self.v * 10)
        world.add_object(ball, 1)