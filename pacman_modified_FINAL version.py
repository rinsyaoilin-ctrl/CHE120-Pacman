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
from math import cos, pi, sin   #[KL] for the trajectories of the explosions' flames
from random import choice
from turtle import *
from freegames import floor, vector
from PIL import Image

import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# [BJ] Convert both goose sprites into GIFs for Turtle animation
for i, filename in enumerate(("goose.png", "goose 2.png"), start=1):
    img = Image.open(filename)
    img = img.resize((32, 32), Image.Resampling.NEAREST)
    img.save(f"goose{i}.gif")

# [BJ] adds in sprite for pacman
img = Image.open("student1.png")
img = img.resize((42, 42), Image.Resampling.NEAREST)
img.save("student1.gif")

# [BJ] adds in sprite for energy drink
img = Image.open("energy_drink.png")
img = img.resize((42,42), Image.Resampling.NEAREST)
img.save("energy_drink.gif")

# [BJ] Register both goose animation frames and student sprite with Turtle (and now energy drink)
screen = Screen()
screen.register_shape("goose1.gif")
screen.register_shape("goose2.gif")
screen.register_shape("student1.gif")
screen.register_shape("energy_drink.gif")

winning_score = 200 # [RT] this is the amount of points to win 

state = {'score': 0, 'lives':3, 'game_over': False} #[RT] Stores the score and remaining lives, and has gameover screen to false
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

#[KL]: sets up the original position in the board, for pacman and for geese
start_tiles = tiles[:]
start_pacman = (pacman.x, pacman.y)
start_ghosts = [(point.x, point.y, course.x, course.y) for point, course in ghosts]

#[KL]: #number of animation frames and amount of sparks in the animation
explosion_frames = 20
sparks = 12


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



def win():
    state['game_over'] = True 
    clear()
    path.clear()
    writer.clear()
    lives_writer.clear()
    writer.up()
    writer.color('gold')
    writer.goto(0,60)
    writer.write('YOU WIN!' , align='center', font=('Arial', 30, 'bold'))
    
    writer.color()
    writer.goto(0,10)
    writer.write('You managed to outsmart the campus geese!', align='center', font=('Arial', 12, 'normal'))
    
    writer.goto(0, -30)
    writer.write(f"Final score: {state['score']}", align='center', font=('Arial', 18, 'normal'))
    drink.hideturtle()
    update()
    
# [RT]: this funciton clears the geese and student, path, and the old score, and the text for lives 
#this makes it os that the win screen is only visible 
#writer up lifts the pen so there are no lines drawn in unwated places
# we coloured the text gold with writer colour 
# writer go to sets up the position of the textthen writes the words You win, with center alignment and text sizings
# writer also writes the final score and printing the score the user had, with center alignment and text sizings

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

#[KL]: function that resets the game, so that the user doesn't have to restart it on their own every time 
def reset():
    # [BJ]used to delay spawn time of drink. powered_up = False makes it so it does not spawn at the start of the game
    global powered_up, drink_available
    powered_up = False
    drink_available = False

    schedule_drink()
    
#[KL] as it resets the game, the score comes to zero; the pebbles are back on the grid; the pacman(student) is at the starting position, aiming the same direction
    state['score'] = 0
    state['score'] = 0
    tiles[:] = start_tiles
    pacman.x, pacman.y = start_pacman
    aim.x, aim.y = 5, 0


#[KL]: loop; checks for all the indexes in the ghosts lists
# current position of the vector of ghost of index i
# current direction of the vector
# these define the starting location and direction of movement of ghost i
    for i in range(len(ghosts)):
        point = ghosts[i][0]
        course = ghosts[i][1]
        start = start_ghosts[i]

# there are four ghosts(geese) so it goes from indexes 0 to 3 
        point.x = start[0]
        point.y = start[1]
        course.x = start[2]
        course.y = start[3]

# erasing what turtle drew; draws them again calling functions world() and restarts the loop move()
    path.clear()
    world()
    writer.clear()
    writer.goto(160, 160)
    writer.write(state['score'])
    move()
    
# [BJ] Controls the goose animation frames
frame = 1
# [BJ] Counts game updates to control flap speed
flap_counter = 0


def move():
    """Move pacman and all ghosts."""
    global frame, flap_counter, drink_available, powered_up
    flap_counter += 1
    # [BJ] Switch between wings-up and wings-down every 600 ms
    if flap_counter >= 6:
        frame = 3 - frame
        flap_counter = 0
    if state['game_over']:
        return
        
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

    # [BJ] displays the drink sprite when spawned, and at the spawn coordinates
    if drink_available:
        goto(drink_x, drink_y)
        shape("energy_drink.gif")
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
          # [BJ] Display the current goose animation frame
        shape("goose1.gif" if frame == 1 else "goose2.gif")
        stamp()

    update()

    # [BJ] if drink has been spawned and pacman gets close to the drink, makes drink dissapear and gives pacman the powerup
    if drink_available and abs(pacman - vector(drink_x, drink_y)) < 20:
        drink_available = False
        powered_up = True


    # [BJ] if not powered_up tells us if the pacman has not touched the drink yet it will continue with its old code and lose a liife
    # [BJ] else: tells us that if it is powered_up it will beat the ghosts. ghosts.pop(i) removes the ghost based on its index number
    # [BJ] state['score'] += 40 means that if you beat a ghost your score increases by 40 points
    for i, (point, course) in enumerate(ghosts):
        if abs(pacman - point) < 20:
            if not powered_up:
                explode()
                return
            else:
                ghosts.pop(i)
                state['score'] += 40

# [RT]: the 'for' line goes through each ghost 
#if the ghost touches pacman then it decreases a life by one unit and then updates and redraws the lives remaining 
# 'if state['lives'] line checks if the lives are greater than 0 meaning if there are any lives still remaining, and resets the game
# for the if state['score'], when you reach 200 points, the screen will display the winning screen and stop movement    
    if state['score'] >= winning_score:
        win()
        return
    
    ontimer(move, 100)


#[KL]: function that 'explodes' the pacman(student) when he collides with the ghosts(geese), basically puts on the image drawings of the sparks
def explode(frame_number=0):
    clear()   #erasing the previous frame before putting on the next one

  #frame 0 is the first 
    # loop; checks for each ghosts; 
    for point, course in ghosts:
        up()   #turtle's pen is up to draw
        goto(point.x + 10, point.y + 10)   #center of the tile
        shape("goose1.gif" if frame == 1 else "goose2.gif")  
        dot(20, "red")
        stamp()

    if frame_number < 3:
        goto(pacman.x + 10, pacman.y + 10)
        shape(f"goose{frame}.gif") #f-strings allows for the function to look inside the {} and replace it with the variable's value
        stamp()  #function used in turtle graphics, leaves a copy of the shape, erases it after

    cx = pacman.x + 10  #center of the student figure
    cy = pacman.y + 10

    # the 'fireball' changes in the diameter; it goes from growing its size to decreasing
    #20 px is the minimal size, and then each frame it is given 8 pixels; min() controls the change in size because it chooses the min value while counting how far into the explosion frames it is going
    size = 20 + 8 * min(frame_number, explosion_frames - frame_number)

    #smaller dots, yellow and white; white appear in the end
    goto(cx, cy)
    dot(size, 'orange')
    dot(size * 0.6, 'yellow')
    if frame_number < 5:
        dot(size * 0.3, 'white')

    # the sparks's radius grows with each frame, and their size decreases until 2px 
    distance = 10 + frame_number * 7
    spark_size = max(2, 8 - frame_number // 2)
    for i in range(sparks):
        angle = 2 * pi * i / sparks
        goto(cx + cos(angle) * distance, cy + sin(angle) * distance)
        dot(spark_size, 'gold')

    update()

    if frame_number < explosion_frames:
        ontimer(lambda: explode(frame_number + 1), 80)   #calls the next frame in 80ms, the aniamtion goes fram by frame
    else:
        state['lives'] -= 1  #one life is lost after the last frame: the student has exploded
        draw_lives()   

        if state['lives'] > 0:  #if the user still has lives, the game resets, if not, the interface 'game over' is displayed [KL]
            reset()
        else:
            show_game_over()



def show_game_over():
    """Display Game Over and the final score."""
    # [JL] Set the game-over flag to True. The move() function checks this flag and returns without moving characters or scheduling another movement step.
    state['game_over'] = True
    # Clear the default turtle's drawings, which include the student and goose stamps.
    clear()
    # Remove the maze and pebbles drawn by path.
    # Each turtle has its own drawings, so clear() above does not remove drawings made by path or writer.
    path.clear()
    # Remove the previous score text before writing the game-over message. This does not change state['score'].
    writer.clear()
    
    # Let the turtle write the GAME OVER message.
    writer.up()
    writer.color('white')
    writer.goto(0, 40)
    writer.write(
        'GAME OVER',
        align='center',
        font=('Arial', 28, 'bold')
    )

    writer.goto(0, -20)
    # The f-string inserts the current score from the state dictionary into the message.
    writer.write(
        f"Final score: {state['score']}",
        align='center',
        font=('Arial', 18, 'normal')
    )
    drink.hideturtle()
    update()
    
# [BJ] putting drink in the game. code was bugging out so CGPT helped debug the code and allow the drink to be spawned properly
# [BJ] drink=Turtle() puts it into the turtle library
# [BJ] .penup and .hideturtle keeps the game clean by preventing lines when turtle moves, and hiding turtle cursor
drink=Turtle()
drink.shape("energy_drink.gif")
drink.penup()    
drink.hideturtle()

#[BJ] coordinate variables for drink
drink_x = 0
drink_y = 0

# [BJ] drink_available initially false to stop it from spawning at the start
# [BJ] powered_up initially false so pacman does not have powerup on spawn
drink_available = False
powered_up = False
drink_timer = 0

# [BJ] function for drink spawn
def spawn_drink():
    """spawns energy drink for pacman to consume to beat the ghosts for extra score points"""
    # global allows the function to access variables outside of it
    global drink_x, drink_y, drink_available
    
    # [BJ] lets you call randint()
    
    # [BJ] randint chooses a random number from the range given. 
    # [BJ] * 20 + 10 is for placement based on pixels. each "square" or tile is 20 pixels long and so +10 centers the sprite
    # [BJ] the originla offset function used to dettermin if the tile is a wall or not. if wall then will not spawn the drink and will choose another tile
    from random import randint
    x = randint(-10,9) * 20 + 10
    y = randint(-10, 9) * 20 + 10
    index = offset(vector(x, y))
    while tiles[index]!=1 :
        x = randint(-10,9) * 20 + 10
        y = randint(-10, 9) * 20 + 10
        index = offset(vector(x,y))

    # [BJ] variablees for drink coordinates and for spawn
    drink_x = x
    drink_y = y
    drink_available = True


    # [BJ] actually makees the drink appear on the screen
    drink.goto(x, y)
    drink.showturtle()
    print(drink.getscreen().getcanvas())
    update()


def schedule_drink():
    """delays drink spawn and resets timer after each loss of a life"""
    global drink_timer 
    drink_timer += 1
    version = drink_timer
    ontimer(lambda: spawn_drink_if_current(version), 50000)
# [BJ] drink_timer += 1 increases and makes it the newst timer
# [BJ] version = drink_timer saves the current timer version 
# [BJ] ontimer will trigger if current timer hits 50 seconds and will run spawn_drink_if_current(version)

def spawn_drink_if_current(version):
    if version == drink_timer and not state['game_over']:
        spawn_drink()
# [BJ] if game not over by the 50s mark, and if newest timer version, spawn drink
    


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
        
        
        
def show_instructions():
    """Explain the controls and rules before starting the game."""
    # [JL] Use a black background and white text so the instructions are easy to read before the maze is drawn.
    bgcolor('black')
    # Lift the pen up so no unwanted lines will be drawn.
    writer.up()
    writer.color('white')
    
    # Move to a position above the screen's centre.
    # Turtle's center is (0, 0), and position y values move upward.
    writer.goto(0, 145)
    # The font tuple specifies the font family, size, and style.
    writer.write(
        'CAMPUS GOOSE CHASE',
        align='center',
        font=('Arial', 20, 'bold')
    )

    # Store each instruction as a separate string in a list.
    # This lets one loop display all lines consistently, instead of repeating the drawing commands for every sentence.
    instructions = [
    'Use the arrow keys to move the student.',
    'Follow grey paths; avoid green walls.',
    'Collect pebbles: 1 point each.',
    'Normally, you must avoid the geese.',
    'Eat energy drink to catch geese!',
    'Each goose caught earns 40 points.',
    'Energy drink appears at random maze locations.',
    'Reach 200 points to win!',
    'You have 3 lives and no time limit.',
    'Without power-up, a goose costs 1 life.',
    'Lose all 3 lives and the game ends.',
    'Close the window to exit.'
    ]
    
    # Starts the first instruction at y = 100, leaving space between the title and the instruction text.
    y = 100
    # Each repetition takes the next string from instructions and stores it temporarily in the variable line.
    for line in instructions:
        writer.goto(0, y)
        writer.write(
            line,
            align='center',
            font=('Arial', 11, 'normal')
        )
        # Move the next sentence 20 pixels lower
        y -= 20
        
    # Write the instruction for start playing the game.
    writer.goto(0, -175)
    writer.write(
        'Press SPACE to start',
        align='center',
        font=('Arial', 16, 'bold')
    )
    
    # Register start_game as the callback for releasing Space.
    # There are no parentheses after start_game because it must run when the key event occurs, rather than immediately.
    onkey(start_game, 'space')
    # Give the Turtle window keyboard focus so it can receive the player's Space key event.
    listen()
    # Display the completed instruction screen.
    # This is necessary because tracer(False) disables automatic screen updates in the existing setup code.
    update()


def start_game():
    """Remove the instructions and begin gameplay."""
    # [JL] Remove Space's callback after the first start.
    # Otherwise, pressing Space again could call move() again and create additional timer sequences, making movement too fast.
    onkey(None, 'space')
    
    # Clear only the writer's text, removing the instructions without resetting the other Turtle objects.
    writer.clear()
    writer.goto(160, 160)
    writer.color('white')
    writer.write(state['score'])

    # Connect each arrow key to a direction change.
    # Each lambda is a no-argument callback that supplies the appropriate x and y movement values when the key is released.
    # These bindings also work if already present in the setup.
    onkey(lambda: change(5, 0), 'Right')
    onkey(lambda: change(-5, 0), 'Left')
    onkey(lambda: change(0, 5), 'Up')
    onkey(lambda: change(0, -5), 'Down')

    draw_lives()
    world()
    listen()
    move()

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
show_instructions()
schedule_drink()
done()
