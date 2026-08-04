from turtle import Turtle, Screen

# This file runs the main game loop.
# This keeps the paddles, ball, scoring, and screen updates working in order.


import score_design
from Ball import Ball
from Padel2 import Padel2
from Padel1 import Padel1
from score_design import Design, Score, ScoreKeep


# Screen Setup
screen = Screen()
screen.setup(width = 800, height = 600)
screen.bgcolor("black")
screen.title("Abbas's Pong Game")
screen.listen()
screen.tracer(0)

# Instantiations
R_Padel = Padel1()
L_Padel = Padel2()
ball = Ball()
design = Design()
R_Padel_score = Score(80)
L_Padel_score = Score(-80)
score_keep = ScoreKeep()







#Key Bindings - Right Padel
screen.onkeypress(R_Padel.up_start, "Up")
screen.onkeyrelease(R_Padel.up_stop, "Up" )
screen.onkeypress(R_Padel.down_start, "Down")
screen.onkeyrelease(R_Padel.down_stop, "Down")

#Key Bindings - Left Padel
screen.onkeypress(L_Padel.up_start, "w")
screen.onkeyrelease(L_Padel.up_stop, "w" )
screen.onkeypress(L_Padel.down_start, "s")
screen.onkeyrelease(L_Padel.down_stop, "s")







#Game Function Calling

design.draw_border()

#Function that organises the game logic in chronological order
def game_movement_loop():
    game_is_over = False

    R_Padel.movement()
    L_Padel.movement()
    ball.move()
    ball.bounce()
    ball.collision(R_Padel.padel)
    ball.collision(L_Padel.padel)
    ball.miss(L_Padel.padel, R_Padel.padel,  L_Padel_score.score_iteration, R_Padel_score.score_iteration)
    game_is_over = score_keep.final_message( L_Padel_score.score, R_Padel_score.score, ball)
    screen.update()

    if game_is_over:
        pass
    else:
        screen.ontimer(game_movement_loop, 20)




design.draw_border()
game_movement_loop()
design.penup()

screen.mainloop()
