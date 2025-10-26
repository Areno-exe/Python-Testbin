from ursina import *

app = Ursina('Test Bin') # Creates window

# most things in ursina are Entities. An Entity is a thing you place in the world.
# you can think of them as GameObjects in Unity or Actors in Unreal.
# the first parameter tells us the Entity's model will be a 3d-model called 'cube'.
# ursina includes some basic models like 'cube', 'sphere' and 'quad'.

def button_action():
    print('You have invoked the click.')
def mouse_enter():
    player.color=color.green
def mouse_exit():
    player.color=color.azure

player=Entity(model='cube', color=color.azure,scale=2,collider='box',on_mouse_enter=mouse_enter,
    on_mouse_exit=mouse_exit)
textplayer=Text(text='Click Me!',parent=player,always_on_top=True,scale=6,position=(-.275,.075))


def update():
    player.x += held_keys['d']*5*time.dt #time.dt automatically gets called every engine frame
    player.x -= held_keys['a']*5*time.dt
    player.z -= held_keys['w']*5*time.dt
    player.z += held_keys['s']*5*time.dt
    camera.rotation_y -= held_keys['q']*5*time.dt
    camera.rotation_y += held_keys['e']*5*time.dt

# this part will make the player move left or right based on our input.
# to check which keys are held down, we can check the held_keys dictionary.
# 0 means not pressed and 1 means pressed.
# time.dt is simply the time since the last frame. by multiplying with this, the
# player will move at the same speed regardless of how fast the game runs.

def input(key):
    if key == 'space':
        player.y += 1
        invoke(setattr, player, 'y', player.y-1, delay=.25)
player.on_click=button_action
app.run() #Runs app