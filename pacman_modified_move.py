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

state = {'score': 0}
path = Turtle(visible=False)
writer = Turtle(visible=False)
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


#[Kira Lyakh, CHE8, 21246029]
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
