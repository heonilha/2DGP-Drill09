from pico2d import *
from game_world import world
def handle_events():
    pass

def reset_world():
    pass

def update_world():
    world.update()
    pass

def render_world():
    clear_canvas()
    world.render()
    update_canvas()
    pass

running = True
open_canvas()
reset_world()
while running:
    handle_events()
    update_world()
    render_world()
    delay(0.01)
close_canvas()