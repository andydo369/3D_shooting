from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import random

#build app
app = Ursina()

#create platform
platform = Entity(model="cube", scale=(100,1,100), color=color.white, texture="white_cube", texture_scale=(100,100), collider="box")
player = FirstPersonController()

#create walls
wall1 = Entity(model="cube", scale=(100,12,1), color=color.white50, collider="box", x=0, z=49)
wall2 = Entity(model="cube", scale=(100,12,1), color=color.white50, collider="box", x=0, z=-49)
wall3 = Entity(model="cube", scale=(100,12,1), color=color.white50, collider="box", x=49, z=0, rotation_y=90)
wall4 = Entity(model="cube", scale=(100,12,1), color=color.white50, collider="box", x=-49, z=0, rotation_y=90)

gun = Entity(parent=camera, model="blaster/gun.obj", color=color.gray, origin_y=-0.5, scale=(0.1,0.1,0.1), position=(2,-1,2.5), collider="box", rotation=(0,-90,0))
player = FirstPersonController(y=0, origin_y=-0.5)
player.gun = gun
#create targets
bullets = []
targets = []
for i in range(20):
    x = random.randrange(-49,49,2)
    y = random.randrange(3,6,1)
    z = random.randrange(-49,49,2)
    target = Entity(model="cube", color=color.white, position=(x,y,z), texture="target.jpg", scale=(1,1,0.1), dx=0.06, collider="box")
    target.collider = BoxCollider(target, size=(2,2,2))
    targets.append(target)

# Input function (URSINA AUTOMATICALLY CALLS)
def input(key):
    global bullets
    if key == "left mouse down" and player.gun:
        bullet = Entity(parent=gun, model="cube", scale=0.4, position=(0,0.5,0), speed=3, color=color.black, collider="box", rotation_y=90)
        bullets.append(bullet)
        gun.blink(color.white)
        bullet.world_parent = scene

#update function (USRINA AUTOMATICALLY CALLS)
def update():
    if held_keys["escape"]:
        application.quit()

    for t in targets:
        t.x += t.dx
        if t.x > 49:
            t.x = 49
            t.dx *= -1
        if t.x < -49:
            t.x = -49
            t.dx *= -1

    global bullets
    if len(bullets) > 0:
        for b in bullets:
            b.position += b.forward * 8
            hit_info = b.intersects()
            if hit_info.hit:
                if hit_info.entity in targets:
                    targets.remove(hit_info.entity)
                    destroy(hit_info.entity)
                    destroy(b)
                    bullets.remove(b)

                    if len(targets) == 0:
                        msg = Text(text="You Win!", scale=2, origin=(0,0), color=color.blue)
                        application.quit()



if __name__ == "__main__":
    app.run()