from turtle import Turtle
import random

BALL_SPEED = 1

# Creates and controls the ball.
# Handles movement, bouncing, paddle hits, misses, and resetting.

class Ball(Turtle):

# Sets up the ball at the start of the game.
# Gives it its shape, color, position, and starting movement speed.
    def __init__(self):
        super().__init__()
        self.new_x = None
        self.new_y = None
        self.shape("circle")
        self.penup()
        self.color("white")
        self.shapesize(stretch_wid = 0.5, stretch_len= 0.5)
        self.goto(x= 0, y= 0)
        self.speed(BALL_SPEED)
        self.x_move = 6
        self.y_move = 6

# Moves the ball every frame.
# It updates the ball's position using its current x and y movement values.
    def move(self):
        self.new_x = self.xcor() + self.x_move
        self.new_y = self.ycor() + self.y_move
        self.goto(self.new_x, self.new_y)

# Makes the ball bounce off the top and bottom walls.
# It reverses the vertical direction when the ball reaches the screen edge.
    def bounce(self):
         if self.ycor() >= 280 or self.ycor() <= -280:
             self.y_move *= -1

# Checks whether the ball hits a paddle.
# If the ball is close enough to the paddle, it bounces back.
    def collision(self, paddle):
        x_distance = abs(self.xcor() - paddle.xcor())
        y_distance = abs(self.ycor() - paddle.ycor())


        if x_distance < 15 and y_distance < 35 and self.xcor() > 340 or x_distance < 15 and y_distance < 35 and self.xcor() < -340:
            self.x_move *= -1

# Resets the ball after someone scores.
# Sends it back to the center and changes its horizontal direction.
    def ball_reset(self):
        self.goto(0,0)
        self.x_move *= -1


# Checks whether the ball has gone past a paddle.
# If someone misses, the opposite player scores and the ball resets.
    def miss(self, l_paddle, r_paddle, l_paddle_iterate, r_paddle_iterate):

        #Left Paddle Distance Calculation
        l_y_distance = abs(self.ycor() - l_paddle.ycor())
        l_x_distance = abs(self.xcor() - l_paddle.xcor())

        # Right Paddle Distance Calculation
        r_y_distance = abs(self.ycor() - r_paddle.ycor())
        r_x_distance = abs(self.xcor() - r_paddle.xcor())

        if  l_y_distance > 35 and l_x_distance > 15 and self.xcor() < -400:
           r_paddle_iterate()
           self.ball_reset()

        elif r_y_distance > 35 and r_x_distance > 15 and self.xcor() > 400:
           l_paddle_iterate()
           self.ball_reset()




