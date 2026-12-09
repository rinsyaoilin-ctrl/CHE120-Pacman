# Campus Goose Chase - CHE 120
Campus Goose Chase is a modified Python Pacman game featuring a student navigating a campus maze filled with geese. Collect pebbles, survive encounters, and use an energy drink to catch geese. Reach 200 points or more to win!

# Group Members
- Brayden Jia [braydenjia]
- Joy Lin [rinsyaoilin-ctrl]
- Kira Lyakh [kira-lyakh]
- Ryan Tredanio [ryan-oss-del]

# Download the Game
Click Code → Download ZIP on this repository, then extract the download folder.

# Requirements
- Python 3 with working Turtle/Tk support
- freegames
- Pillow

Install the additional packages:

python3 -m pip install freegames Pillow

On Windows, use python instead of python3 if needed.

# Run the Game
The final combined file is:

pacman_modifies_final version.py

Keep these images in the same folder as that file:
- goose.png
- goose 2.png
- student1.png
- energy_drink.png

From that folder, run:

python3 "pacman_modifies_final version.py"

The program creates GIF versions of these images automatically. You can also open the final Python file in Spyder and run it using an environment with the required packages installed.

# Objective
Guide the student through the campus maze and reach 200 points or more before losing all three lives. Collect pebbles and use an energy drink to turn the tables on four roaming geese. There is no time limit.

# Controls
- Press Space on the instruction screen to start the game.
- Use arrow keys on the keyboard to move up, down, left, and right.
- Stay on the grey paths, green areas are maze walls and cannot be crossed.
- The student continues moving in the selected path until blocked by a wall or directed elsewhere.
- Close the game window to exit.

# Scoring
Each black pebble collected earns 1 point. The maze initially contains 160 pebbles. Catching a goose while powered up earns 40 points and removes that goose from the maze. Pebbles alone cannot reach the winning score, so catching geese is necessary.

# Energy Drink
An energy drink is scheduled to appear after 50 seconds, at a random path tile that still contains a pebble. The first countdown begins when the instruction screen opens. Losing a life starts a new countdown.

Collect the drink by moving close to it. It activates a power that lets the student catch geese without losing a life. The power has no time limit, remains active after catching a goose, and is cleared when an attempt resets. Collecting the drink itself awards no points.

# Lives and Collisions
The player begins with three lives. Touching any goose without the powerup triggers an explosion animation, pauses movement, and removes one life.
If lives remain, the game automatically begins another attempt. The student and geese return to their starting positions, all pebbles are restored, and the score resets to zero. Used lives are not restored.

# Winning and Losing
Win: Reach at least 200 points. Movement stops and a YOU WIN! Screen displays the final score.

Lose: Lose all lives. A GAME OVER screen displays the score from the final attempt. Scores do not accumulate across attempts.

# Changes from the Original
- Student and animated goose characters.
- Campus-themed paths and scenery.
- Three lives with automatic resets.
- Energy-drink power-up and goose-catching.
- A 200-point victory condition.
- Collision explosion animation.
- Instruction, victory, and game-over screens.

# Project Files
The repository includes the final combined game, the original Pac-Man code, earlier development versions, and supporting images.

Run the final combined file listed above. Other Python versions document the development process and may contain only some features.

# Credits
Based on Pacman from Free Python Games, by Grant Jenks and contributors.

- https://grantjenks.com/docs/freegames/pacman.html
- https://github.com/grantjenks/free-python-games

Artwork Credits: All images were drawn by Brayden Jia [braydenjia]

Created as a group project for CHE 120
