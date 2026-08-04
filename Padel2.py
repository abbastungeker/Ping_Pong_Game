from turtle import Turtle
from Padel1 import Padel1

# Creates and controls the left paddle.
# It reuses the movement logic from Padel1.
class Padel2(Padel1):

# Sets up the left paddle using the parent paddle class.
# This gives it the same movement system as the right paddle.
    def __init__(self):
        super().__init__()

# Creates the actual left paddle on the screen.
# It is placed on the left side instead of the right side.
    def padel_creation(self):
        padel = Turtle()
        padel.hideturtle()
        padel.shape("square")
        padel.color("white")
        padel.shapesize(stretch_wid=0.7, stretch_len=2.7, outline=1)
        padel.penup()
        padel.goto(x=-360, y=0)
        padel.setheading(90)
        padel.speed(50)
        padel.showturtle()
        self.padel = padel