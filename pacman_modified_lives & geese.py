"""Pacman, classic arcade game.

Exercises

1. Change the board.
2. Change the number of ghosts.
3. Change where pacman starts.
4. Make the ghosts faster/slower.
5. Make the ghosts smarter.
"""

from random import choice
from turtle import *
from freegames import floor, vector
from PIL import Image

import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# Convert both goose sprites into GIFs for Turtle animation
for i, filename in enumerate(("goose.png", "goose 2.png"), start=1):
    img = Image.open(filename)
    img = img.resize((32, 32), Image.Resampling.NEAREST)
    img.save(f"goose{i}.gif")

# adds in sprite for pacman
img = Image.open("student1.png")
img = img.resize((42, 42), Image.Resampling.NEAREST)
img.save("student1.gif")

# Register both goose animation frames and student sprite with Turtle
screen = Screen()
screen.register_shape("goose1.gif")
screen.register_shape("goose2.gif")
screen.register_shape("student1.gif")





state = {'score': 0, 'lives':3} #[RT] Stores the score and remaining lives
path = Turtle(visible=False)
writer = Turtle(visible=False)
lives_writer = Turtle(visible=False)  #[RT]displays lives
aim = vector(5, 0)
pacman = vector(-40, -80)
ghosts = [
    [vector(-180, 160), vector(5, 0)],
    [vector(-180, -160), vector(0, 5)],
    [vector(100, 160), vector(0, -5)],
    [vector(100, -160), vector(-5, 0)],
]
# fmt: off
tiles = [
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0,
    0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0,
    0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0,
    0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 0, 0,
    0, 1, 1, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 0, 0, 0, 0,
    0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0,
    0, 1, 0, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0,
    0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0,
    0, 0, 0, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0, 0,
    0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 0, 0,
    0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0,
    0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0,
    0, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 0, 0, 0, 0,
    0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0,
    0, 1, 1, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 0, 0, 0, 0,
    0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0,
    0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
]
# fmt: on

start_tiles = tiles[:]
start_pacman = (pacman.x, pacman.y)
start_ghosts = [(point.x, point.y, course.x, course.y) for point, course in ghosts]


def square(x, y):
    """Draw square using path at (x, y)."""
    path.up()
    path.goto(x, y)
    path.down()
    path.begin_fill()

    for count in range(4):
        path.forward(20)
        path.left(90)

    path.end_fill()


def offset(point):
    """Return offset of point in tiles."""
    x = (floor(point.x, 20) + 200) / 20
    y = (180 - floor(point.y, 20)) / 20
    index = int(x + y * 20)
    return index


def valid(point):
    """Return True if point is valid in tiles."""
    index = offset(point)

    if tiles[index] == 0:
        return False

    index = offset(point + 19)

    if tiles[index] == 0:
        return False

    return point.x % 20 == 0 or point.y % 20 == 0


def world():
    """Draw world using path."""
    bgcolor('green')
    path.color('light grey')

    for index in range(len(tiles)):
        tile = tiles[index]

        if tile > 0:
            x = (index % 20) * 20 - 200
            y = 180 - (index // 20) * 20
            square(x, y)

            if tile == 1:
                path.up()
                path.goto(x + 10, y + 10)
                path.dot(2, 'black')

def draw_lives():
    
    lives_writer.clear()
    lives_writer.color('white')
    lives_writer.up()
    lives_writer.goto(-190, 195)
    lives_writer.write('Lives: ' + str(state['lives']))
#[RT]: this function draws the lives on the top left of the screen
# .clear() clears the old text for lives
# .up lifts the pen up 
# .goto moves to the position in the brackets
# .write displays the number of current lives you have along with the word lives


def reset():
    
    state['score'] = 0
    tiles[:] = start_tiles
    pacman.x, pacman.y = start_pacman
    aim.x, aim.y = 5, 0
#add comments
    for i in range(len(ghosts)):
        point = ghosts[i][0]
        course = ghosts[i][1]
        start = start_ghosts[i]

        point.x = start[0]
        point.y = start[1]
        course.x = start[2]
        course.y = start[3]

    path.clear()
    world()
    writer.clear()
    writer.goto(160, 160)
    #writer.color{'white'}
    writer.write(state['score'])
    move()
    
# Controls the goose animation frames
frame = 1
# Counts game updates to control flap speed
flap_counter = 0

def move():
    """Move pacman and all ghosts."""
    global frame, flap_counter
    flap_counter += 1
    # Switch between wings-up and wings-down every 600 ms
    if flap_counter >= 6:
        frame = 3 - frame
        flap_counter = 0
        
    writer.undo()
    writer.write(state['score'])

    clear()

    if valid(pacman + aim):
        pacman.move(aim)

    index = offset(pacman)

    if tiles[index] == 1:
        tiles[index] = 2
        state['score'] += 1
        x = (index % 20) * 20 - 200
        y = 180 - (index // 20) * 20
        square(x, y)

    up()
    goto(pacman.x + 10, pacman.y + 10)
    shape("student1.gif")
    stamp()

    for point, course in ghosts:
        if valid(point + course):
            point.move(course)
        else:
            options = [
                vector(5, 0),
                vector(-5, 0),
                vector(0, 5),
                vector(0, -5),
            ]
            plan = choice(options)
            course.x = plan.x
            course.y = plan.y

        up()
        goto(point.x + 10, point.y + 10)
          # Display the current goose animation frame
        shape("goose1.gif" if frame == 1 else "goose2.gif")
        dot(20, "red")
        stamp()

    update()


    for point, course in ghosts:
        if abs(pacman - point) < 20:
            state['lives'] -= 1
            draw_lives()

            if state['lives'] > 0:
                reset()
            else:
                show_game_over()

            ontimer(move, 100)
            return
# [RT]: the 'for' line goes through each ghost 
#if the ghost touches pacman then it decreases a life by one unit and then updates and redraws the lives remaining 
# 'if state['lives'] line checks if the lives are greater than 0 meaning if there are any lives still remaining, and resets the game
    ontimer(move, 100)

def show_game_over():
    """Display Game Over and the final score."""

    # Clear the characters, maze, and previous score.
    clear()
    path.clear()
    writer.clear()

    writer.up()
    writer.color('white')
    writer.goto(0, 40)
    writer.write(
        'GAME OVER',
        align='center',
        font=('Arial', 28, 'bold')
    )

    writer.goto(0, -20)
    writer.write(
        f"Final score: {state['score']}",
        align='center',
        font=('Arial', 18, 'normal')
    )

    update()
    
    ontimer(reset, 5000)
    
    
def change(x, y):
    """Change pacman aim if valid."""
    # valid checks for walls in the game terrain.
    # vector() is the displacement that we want,
    # pacman is its current position, 
    # and the new position vector is checked for a wall using the function valid.
    # if valid returns True, this updates the aim variable to the displacement vector
    # and allows the pacman to move in the new direction
    if valid(pacman + vector(x, y)): 
        aim.x = x
        aim.y = y

# predefined functions in turtle.
setup(420, 420, 370, 0)
hideturtle()
tracer(False)
writer.goto(160, 160)
writer.color('white')
writer.write(state['score'])
listen()
# onkey givees a key with its function
# lambda prevents change() from executing immediately.
# Associates the change with the arrow keys.
# Will execute if corresponding keys are pressed.
# 'Right' is the right arrow key,
# 'Left' is left arror, etc
onkey(lambda: change(5, 0), 'Right')
onkey(lambda: change(-5, 0), 'Left')
onkey(lambda: change(0, 5), 'Up')
onkey(lambda: change(0, -5), 'Down')
world()
move()
done()

