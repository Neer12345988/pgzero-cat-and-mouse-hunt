import pgzrun
from random import randint

WIDTH = 600
HEIGHT = 500
TITLE = "The Cat and the Mouse"

score = 0
game_over = False

cat = Actor("cat")
cat.pos = (100, 100)
mouse = Actor("mouse")
mouse.pos = (200, 200)

time = 30

def draw():
    global time
    screen.fill("blue")
    cat.draw()
    mouse.draw()
    screen.draw.text(f"Score: {score}", color = "yellow", topleft = (10, 10))
    screen.draw.text(f"Time left: {time}", color = "yellow", topleft = (500, 10))
    
    if game_over:
        screen.clear()
        screen.fill("black")
        screen.draw.text(f"TIME UP \n FINAL SCORE: {score}", color = "red", fontsize = 40, midtop = (WIDTH / 2, HEIGHT / 2))


def time_up():
    global game_over
    game_over = True

def place_mouse():
    mouse.x = randint(70, WIDTH - 70)
    mouse.y = randint(70, HEIGHT - 70)

score_increment = 10
speed_increment = 2

def increase():
    global score_increment
    score_increment += 5

def speed_up():
    global speed_increment 
    speed_increment += 0.8

def update():
    global score
    if keyboard.left or keyboard.a:
        cat.x -= speed_increment
    if keyboard.right or keyboard.d:
        cat.x += speed_increment
    if keyboard.up or keyboard.w:
        cat.y -= speed_increment
    if keyboard.down or keyboard.s:
        cat.y += speed_increment

    if cat.colliderect(mouse):
        score += score_increment 
        place_mouse()

def time_track():
    global time
    time -= 1
    screen.draw.text(f"Time left: {time}", color = "yellow", topleft = (100, 100))

clock.schedule(time_track, 1.0)
clock.schedule(time_track, 2.0)
clock.schedule(time_track, 3.0)
clock.schedule(time_track, 4.0)
clock.schedule(time_track, 5.0)
clock.schedule(time_track, 6.0)
clock.schedule(time_track, 7.0)
clock.schedule(time_track, 8.0)
clock.schedule(time_track, 9.0)
clock.schedule(time_track, 10.0)
clock.schedule(time_track, 11.0)
clock.schedule(time_track, 12.0)
clock.schedule(time_track, 13.0)
clock.schedule(time_track, 14.0)
clock.schedule(time_track, 15.0)
clock.schedule(time_track, 16.0)
clock.schedule(time_track, 17.0)
clock.schedule(time_track, 18.0)
clock.schedule(time_track, 19.0)
clock.schedule(time_track, 20.0)
clock.schedule(time_track, 21.0)
clock.schedule(time_track, 22.0)
clock.schedule(time_track, 23.0)
clock.schedule(time_track, 24.0)
clock.schedule(time_track, 25.0)
clock.schedule(time_track, 26.0)
clock.schedule(time_track, 27.0)
clock.schedule(time_track, 28.0)
clock.schedule(time_track, 29.0)


clock.schedule(increase, 5.0)
clock.schedule(increase, 10.0)
clock.schedule(increase, 15.0)
clock.schedule(increase, 20.0)
clock.schedule(increase, 25.0)

clock.schedule(speed_up, 5.0)
clock.schedule(speed_up, 10.0)
clock.schedule(speed_up, 15.0)
clock.schedule(speed_up, 20.0)
clock.schedule(speed_up, 25.0)

clock.schedule(time_up, 30.0)

pgzrun.go()