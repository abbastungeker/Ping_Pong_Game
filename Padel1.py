from turtle import Turtle

# Creates and controls the right paddle.
# Handles paddle creation and movement using keyboard contro
class Padel1:

# Sets up the paddle object.
# Creates the paddle and starts the movement flags as False
    def __init__(self):
        self.padel = None
        self.padel_creation()
        self.moving_up = False
        self.moving_down = False

# Creates the actual right paddle on the screen.
# Sets its shape, color, size, position, and direction.
    def padel_creation(self):
        padel = Turtle()
        padel.hideturtle()
        padel.shape("square")
        padel.color("white")
        padel.shapesize(stretch_wid= 0.7, stretch_len=2.7, outline= 1)
        padel.penup()
        padel.goto(x= 360, y= 0)
        padel.setheading(90)
        padel.speed(50)
        padel.showturtle()
        self.padel = padel

# Starts moving the paddle upward.
# This runs when the up key is pressed.
    def up_start(self):
        self.moving_up = True

# Stops the paddle from moving upward.
# This runs when the up key is released.
    def up_stop(self):
        self.moving_up = False

# Starts moving the paddle downward.
# This runs when the down key is pressed.
    def down_start(self):
        self.moving_down = True

# Stops the paddle from moving downward.
# This runs when the down key is released.
    def down_stop(self):
        self.moving_down = False

# Moves the paddle while a key is being held.
# It moves up or down depending on which movement flag is True.
    def movement(self):
        if self.moving_up:
            self.padel.forward(20)
        if self.moving_down:
            self.padel.backward(20)

