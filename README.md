# Python Snake Game

A classic Snake game built using Python and the built-in `turtle` module.

The player controls the snake, collects food to increase their score, and tries to avoid hitting the walls or the snake’s own body.

## Features

* Control the snake using the arrow keys
* Food appears in random locations
* The snake grows after eating food
* The score increases as food is collected
* Detects collisions with walls
* Detects collisions with the snake’s body
* Displays the final score when the game ends

## Controls

| Key         | Action     |
| ----------- | ---------- |
| Up Arrow    | Move up    |
| Down Arrow  | Move down  |
| Left Arrow  | Move left  |
| Right Arrow | Move right |

## Project Files

```text
Python_Snake_Game/
│
├── main.py
├── snake.py
├── Food.py
├── scoreboard.py
└── Game_Over.py
```

### `main.py`

Starts the game, creates the game objects, and runs the main game loop.

### `snake.py`

Creates the snake, controls its movement, and adds new body segments.

### `Food.py`

Creates the food and moves it to a random location after it is eaten.

### `scoreboard.py`

Displays and updates the player’s score.

### `Game_Over.py`

Displays the game-over message and the player’s final score.

## How to Run the Game

Make sure Python is installed on your computer.

Clone the repository:

```bash
git clone https://github.com/abbastungeker/Python_Snake_Game.git
```

Open the project folder:

```bash
cd Python_Snake_Game
```

Run the game:

```bash
python main.py
```

On some Windows computers, you may need to use:

```bash
py main.py
```

## Requirements

* Python 3
* The Python `turtle` module

The `turtle` module comes included with Python, so no additional packages need to be installed.

## How the Game Works

1. The snake automatically moves forward.
2. The arrow keys change the snake’s direction.
3. Eating food increases the score and adds another snake segment.
4. The game ends when the snake hits a wall or its own body.
5. The final score is displayed on the screen.

## What I Learned

This project helped me practise:

* Python classes and objects
* Object-oriented programming
* Functions and methods
* Lists and loops
* Keyboard input
* Collision detection
* Breaking a program into separate files
* Managing objects created from different classes
* Creating and updating a game loop

## Author

Created by [Abbas Tungeker](https://github.com/abbastungeker)
