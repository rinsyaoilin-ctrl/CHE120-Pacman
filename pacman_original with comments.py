# [BJ] Brayden Jia
# [JL] Joy Lin
# [KL] Kira Lyakh
# [RT] Ryan Tredanio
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

state = {'score': 0}
# [JL] This creates a dictionary named state, where 'score' is the key and 0 is its starting value.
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
    # [RT]: This function translates a position to a position in the tiles list
    # [RT]: This is so that the game can check where pacman or a ghost is and see if there is an object like a wall or a pebble there
    x = (floor(point.x, 20) + 200) / 20
    y = (180 - floor(point.y, 20)) / 20
    index = int(x + y * 20)
    return index
# [RT]: def defines the function and point is the parameter, a vector with an x and y position
# [RT]: floor(point.x, 20) what this does is it rounds x down to the start of its pixel in the tile.
# [RT]: x turns the horizontal position and translates it into the column number in the tile list. 
# [RT]: y evaluates the vertical position and translates it into the row number in the tile list. 
# [RT]: The index line joins the column and row from the two lines above into one number in the list

def valid(point):
    """Return True if point is valid in tiles."""
    index = offset(point)

    if tiles[index] == 0:
        return False

    index = offset(point + 19)

    if tiles[index] == 0:
        return False

    return point.x % 20 == 0 or point.y % 20 == 0
# [RT]: this function checks if pacman and the ghosts are able to move to a spot in the maze. So that it does not go into and through walls.
# [RT]: since 0 in the tiles list is a wall, the function will check two corners, the starting corner and the corner diagonally opposite from it, hence the +19, where it adds 19 to both x and y.
# [RT]: if a corner is in a wall then the move will not be executed 
# [RT]: The final line in this function makes sure that the movement only happens when the points of the character actually line up with the 20 pixel tile.
# [RT]: This is so that pacman and the ghosts move in the arranged path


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
# [RT]: This function colours the background black and the path of the maze blue, and also draws the pebbles.
# [RT]: Then it goes through every tile in the list with a loop. The tiles that are valued 0 are walls and they are coloured black.
# [RT]: For the tiles that are greater than 0, the list number is turned into part of the blue path for the maze
# [RT]: If the tile is equal to 1, a white dot (pebble), is drawn in the center of the tile, hence the x +10 and y+10 which is the center of the tile.


def move():
    """Move pacman and all ghosts."""
    writer.undo()
    writer.write(state['score'])
    # [KL] introducing new function "move" with the keyword 'def'
    # original comment, describing the function
    # 'writer' comes from the turtle module; .undo() is a built-in keyword, it stores and reverses an action, so here 'writer' erases the previous score after a game so it can show a different score for the next game; new game is not affected by the previous one; 
    # then 'writer' inserts the current score value, which is a key from the dictionary 'state'. it displays it as a string using .write() keyword

    clear()
    # [KL] removes elements from a dictionary, here dictionary 'state'. The keys that are removed are the score values, so the game comes to the default starting position

    if valid(pacman + aim):
        pacman.move(aim)
    # [KL] if function: the function moves pacman if the next point satisfies 'valid' (function defined above, that returns True if the point is valid in tiles, so if it's not a wall and pacman or ghosts can move)
    # pacman will move to the position of that point, if it is valid. The movement is defined by the vector 'aim'

    index = offset(pacman)
    # [KL] offset is a function defined above which returns offset of points in tiles by translating positions in the tiles list. Here we check on which tile is pacman's position by converting its pixel into an index in the list of 'tiles' above

    if tiles[index] == 1:
        tiles[index] = 2
        state['score'] += 1
        x = (index % 20) * 20 - 200
        y = 180 - (index // 20) * 20
        square(x, y)
    # [KL] if a tile's index from the list 'tiles' is equal to 1 (which is a tile with food dot/pebble); 
    # then the index of that tile is changed to the index value of 2, meaning the pacman moved to this pixel position and 'ate' the food dot;
    # in this case the score updates the points: with each food dot, score of the value 1 is earnt, which is expressed with the shortcut +=. The values are added to the key 'score' of the existing dictionary 'state'. 
    # the tile index is converted to coordinates in pixels, parameters of x and y; 
    # Grid is defined 20 tiles wide with 20 pixels each, so the width of the grid is 400px;
    # now position of x is defined by (modulo 20 tiles)*20 px width - 200 px : 
    #  - the remainder of the division of index (position in 'tiles') by 20 (number of tiles) tells us the column position; 
    #  - the remainder is multiplied by 20 pixels (width of the tile), so it says how many pixels from the edge of the grid the tile is positioned;
    #  - 200 pixels are substracted because the edge is 200 pixels apart from the center of the grid (0,0); so we move from (-200)px to the center
    # the position of y is defined by 180px-(floor division of index by 20 tiles)*20 px
    #  - the floor division gives the full number of the row position
    #  - the value is multiplied by 20 px to see how many pixels there are from the top to that row
    #  - from the top edge we substract that value of pixels, so it says how many pixels from the top of the grid the tile is positioned
    # redraws the square, defined as a function above, using new parameters for x and y

    up()
    goto(pacman.x + 10, pacman.y + 10)
    dot(20, 'yellow')
    # [KL] the same as above, up() lifts the pen to draw. Drawing pen is provided by the module 'turtle'.
    # the same as above, goto() moves the pen to the center of the tile (+10px half a tile)
    # draws a 20-pixel yellow dot, which is the pacman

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
    # [KL] it is a loop; each ghost is a pair of vectors [position, direction] 
    # if function: as before, it checks with 'valid' if the ghost can continue moving in its direction, then it does (shifting the positions with the vector)
    # if not (there is a wall), it picks a new direction from the list of 'options' of vectors. 
    # it is picked randomly using choice()
    # we put values into the existing vector without replacing it, so the ghost has a new direction but at the start of the loop it resets back to the inital vector

        up()
        goto(point.x + 10, point.y + 10)
        dot(20, 'red')
        # [KL] the same as above, up() lifts the pen to draw;
    # the same as above, goto() moves the pen to the center of the tile (+10px half a tile)
    # draws a 20-pixel red dot, which is a ghost

    update()
    # [KL] end of the loop; it is a dictionary method that adds new key-value pairs; here the 'ghosts' list is updated with new vectors

    for point, course in ghosts:
        if abs(pacman - point) < 20:
            return
    # [KL] it is a loop; we verify for each ghost's position
    # if the absolute value so distance between the pacman and the ghost is less than 20px (one tile),
    # then the function stops running; that way we verify for collsions of pacman with the ghosts, if they collide the game ends

    ontimer(move, 100)
    # [KL] end of the loop; function in turtle graphics which schedules a function 'move' to be called again after 100 milliseconds. After that time, the function starts again if the condition in the loop is verified and the game ended 


def change(x, y):
    """Change pacman aim if valid."""
    # [BJ] valid checks for walls in the game terrain.
    # vector() is the displacement that we want,
    # pacman is its current position, 
    # and the new position vector is checked for a wall using the function valid.
    # if valid returns True, this updates the aim variable to the displacement vector
    # and allows the pacman to move in the new direction
    if valid(pacman + vector(x, y)):
        aim.x = x
        aim.y = y

# [BJ] predefined functions in turtle.
setup(420, 420, 370, 0)
hideturtle()
tracer(False)
writer.goto(160, 160)
writer.color('white')
writer.write(state['score'])
listen()
# [BJ] onkey givees a key with its function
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

