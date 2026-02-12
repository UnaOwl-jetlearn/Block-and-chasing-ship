import pgzrun, random, itertools, time

WIDTH = 400
HEIGHT = 400

# Positions of the four corners for the block to move in order 
block_position = [(350,50),(350,350),(50,350),(50,50)]

spaceship = Actor("ship.png")
block_box = Actor("block.png")

spaceship.pos = (200,200)
block_box.pos = (350,50)

positions = itertools.cycle(block_position)

def draw():
    screen.fill("black")
    screen.clear()
    spaceship.draw()
    block_box.draw()

    if spaceship.colliderect(block_box):
        screen.fill("red")
        screen.draw.text("GAME OVER!", (200,200), color = "blue")
        time.sleep(3)
        quit()


def block_moving():
    # bounce_end makes the box bounce off the side of the screen
    animate(block_box, "bounce_end", duration = 2, pos = next(positions))

def next_ship_target():
    x = random.randint(50,350)
    y =  random.randint(50,350)
    
    spaceship.target = x,y
    # Whatever direction the ship is going in the angle will point in the same direction
    target_angle = spaceship.angle_to(spaceship.target)
    target_angle += 360*((spaceship.angle - target_angle + 180)//360)
    animate(spaceship,angle = target_angle, duration = 1, on_finished = move_ship)

def move_ship():
    ani = animate(spaceship, tween = "accel_decel", pos = spaceship.target, duration = 2, on_finished = next_ship_target ) 
    
next_ship_target()

block_moving()

# schedule calls the block_moving function after 2 seconds
clock.schedule_interval(block_moving,2)

pgzrun.go()