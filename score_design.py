from turtle import Turtle
FONT = ("Courier", 20, "normal", "bold")

# Creates the middle line design for the game.
# This is used to draw the dotted line down the center of the screen.

class Design(Turtle):
# Sets up the turtle used for drawing the center line.
# Gives it its color, size, pen settings, and starting position.
    def __init__(self):
        super().__init__()
        self.color("white")
        self.shape("square")
        self.shapesize(stretch_len= 2, stretch_wid= 1 )
        self.penup()
        self.pensize(4)
        self.goto(0,280)
# Draws the dotted center line.
# It draws a short line, skips a space, and repeats down the screen.
    def draw_border(self):
        self.setheading(270)

        iteration = ( 280 + 280 ) / 20
        iteration = int(iteration)
        for draw in range(iteration):
            self.pendown()
            self.forward(20)
            self.penup()
            self.forward(20)


# Creates and controls a player's score.
# Each player has their own score object on the screen.

class Score(Turtle):
# Sets up the score display.
# Starts the score at zero and places it on the screen.
    def __init__(self, position):
        super().__init__()
        self.score = 0
        self.goto(x= position, y = 240)
        self.hideturtle()
        self.color("white")
        self.write(self.score, font= ("Courier", 20, "normal", "bold"))
        self.penup()
        self.pensize(3.5)

# Increases the score by one.
# It clears the old score and writes the updated score.
    def score_iteration(self):
        self.clear()
        self.score += 1
        self.write(self.score, font= ("Courier", 20, "normal", "bold"))


# Sets up the final message writer.
# This turtle stays hidden until it needs to display the winner.
class ScoreKeep(Turtle):
    def __init__(self):
        super().__init__()
        self.color("White")
        self.hideturtle()
        self.penup()
        self.goto(-130,0)
        # self.write(self.write, font=("Courier", 20, "normal", "bold"))

# Displays the final winner message.
# Returns True if the game is over and False if the game should continue.
    def final_message(self, score1, score2, ball_object):
        if score1 == 4 and score1 > score2:
            ball_object.hideturtle()
            ball_object.x_move = 0
            ball_object.y_move = 0
            self.write(f"Left Paddle Player Wins - \n Final Score {score1} - {score2}", font= FONT)
            return True

        elif score2 == 4 and score2 > score1:
            ball_object.hideturtle()
            ball_object.x_move = 0
            ball_object.y_move = 0
            self.write(f"Right Paddle Player Wins - \n Final Score {score1} - {score2}", font= FONT)
            return True

        else:
            return False
