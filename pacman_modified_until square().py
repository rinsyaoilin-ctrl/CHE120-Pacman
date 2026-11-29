"""Pacman, classic arcade game.

Exercises

1. Change the board.
2. Change the number of ghosts.
3. Change where pacman starts.
4. Make the ghosts faster/slower.
5. Make the ghosts smarter.
"""
# [JL] Module docstring that explains the program.
# The numbered exersises are suggestions from the original author.

from random import choice
# [JL] random is a module included with Python. This imports its choice() function, which selects one item from a sequence
# The game uses it later to choose ghost directions.
from turtle import *
# [JL] turtle provides the drawing window, drawing tools, and keyboard/timer functions.
# The * imports its public names, allowing the program to write Turtle(...) instead of turtle.Turtle(...).
# The turtle can be think of as a movable drawing pen. It can travel to coordinates, turn, draw lines, and fill shapes.

from freegames import floor, vector
# [JL] This imports two tools from the separately installed freegames package.
# The tool floor(number, size) helps identify which maze tile pacman occupies. It rounds the coordinate down to a tile boundary.
# For example, floor(37, 20) returns 20 means the position 37 belongs to the tile that starts at 20.
# It does not change the pacman's actual position.
# The tool vector(x, y) stores an x-coordiante and y-coordinate together.
# The game uses vectors for character positions and movement directions.

state = {'score': 0} # [JL] This creates a dictionary named state, where 'score' is the key and 0 is its starting value.
path = Turtle(visible=False)
writer = Turtle(visible=False)
# [JL] The above two dictionaries each call to Turtle() creates a separate drawing object. path draws the maze and food. writer writes the score.
# visible=False hides the turtle's own arrow-shaped icon, but it does not hide its drawings. A hidden turtle can still draw lines, shapes and text.
# Using separate turtles means the game can change the score without erasing the maze.
# To call each dictionary, for example: path.forward(20), the dot in this expression means use the forward action belonging to the path object.
aim = vector(5, 0)
pacman = vector(-40, -80)
# [JL] Both are vectors with two components:(x, y). aim represents movement. pacman represents position.
# The screen's center is (0, 0). Therefore, pacman = vector(-40, -80) starts pacman 40 pixels left and 80 pixels below the center. aim = vector(5, 0) means move 5 pixels right and 0 pixels vertically per movemnet step.
ghosts = [
    [vector(-180, 160), vector(5, 0)],
    [vector(-180, -160), vector(0, 5)],
    [vector(100, 160), vector(0, -5)],
    [vector(100, -160), vector(-5, 0)],
]
# [JL] This is a list containing four smaller lists. Each smaller list represents one ghost's [position, movement].
# For example, ghost 1's starting position is (-180, 160), its starting movement is right:(5, 0).
# Square brackets [...] create a list. Commas separates its items. The outer list holds all ghosts, and each inner list keeps one ghost's position and movement together.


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
# [JL] The maze contains 20 rows with 20 numbers in each row, giving 400 tiles. Each tile represents a 20 by 20 pixel square.
# 0 means a wall or blocked area. 1 means a walkable corridor containing food. 2 means a walkable corridor where food has already been eaten.
# There are initially only 0 and 1. The game changes 1 into a 2 after food is eaten.
# In this game, blue square are corridors, and the black background represents walls.
# Although the numbers are displayed as rows, Python sees one flat list because there is only one surrounding pair of brackets. It is not a list of separate row lists.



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

# [JL] This function draws one filled square with sides of 20 pixels
# def defines a function. x and y are parameters.
# The docstring explains the purpose of this function.
# path.up() lifts the pen.
# path.goto(x, y) moves the pen to the requested location.
# path.down() lowers the pen.
# In turtle, we need to always lift the pen up first before moving to the location we want to have the drawing, otherwise, moving between squares would draw unwanted connecting lines.
# path.begin_fill() starts recording the outline of the shape that will be filled.
# range(4) produces 0, 1, 2, 3, so the loop repeats four times. Each reprtition draws one side and turns left.
# For example: repetition 1 draws right 20 pixels, and turn left. Repetition 2 draws up 20 pixels, and turn left. Repetition 3 draws left 20 pixels, and turn left. Repetition 4 draws down 20 pixels, and turn left.
# Afterward, the turtle returns to its starting position and direction.
# count holds the repetition number, but the function does not need to use its value, it just needs four reprtitions.
# path.end_fill() finishes the shape and fills it usign the turtle's current fill color.
# square() does not choose the color itself. Other code sets path's color before calling it.
# The function also has no explicit return, so Python returns None. Its useful result is the drawing it creates.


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
    bgcolor('black')
    path.color('blue')

    for index in range(len(tiles)):
        tile = tiles[index]

        if tile > 0:
            x = (index % 20) * 20 - 200
            y = 180 - (index // 20) * 20
            square(x, y)

            if tile == 1:
                path.up()
                path.goto(x + 10, y + 10)
                path.dot(2, 'white')


def move():
    """Move pacman and all ghosts."""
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
    dot(20, 'yellow')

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
        dot(20, 'red')

    update()

    for point, course in ghosts:
        if abs(pacman - point) < 20:
            return

    ontimer(move, 100)


def change(x, y):
    """Change pacman aim if valid."""
    if valid(pacman + vector(x, y)):
        aim.x = x
        aim.y = y


setup(420, 420, 370, 0)
hideturtle()
tracer(False)
writer.goto(160, 160)
writer.color('white')
writer.write(state['score'])
listen()
onkey(lambda: change(5, 0), 'Right')
onkey(lambda: change(-5, 0), 'Left')
onkey(lambda: change(0, 5), 'Up')
onkey(lambda: change(0, -5), 'Down')
world()
move()
done()

