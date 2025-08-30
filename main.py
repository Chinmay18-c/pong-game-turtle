import time
from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=800, height=600)
screen.title("Pong Game")
screen.bgcolor("black")
screen.tracer(0)

right_paddle = Paddle((350, 0))
left_paddle = Paddle((-350, 0))
ball = Ball()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(right_paddle.up, "Up")
screen.onkey(right_paddle.down, "Down")
screen.onkey(left_paddle.up, "w")
screen.onkey(left_paddle.down, "s")

game_is_on = False   

def play_game():
    global game_is_on
    ball.reset()
    scoreboard.reset_scores()
    game_is_on = True

    while game_is_on:
        time.sleep(0.1)
        screen.update()
        ball.move_ball()

        # detect collision with wall
        if ball.ycor() > 280 or ball.ycor() < -280:
            ball.bounce_y()

        # detect collision with paddles
        if (ball.distance(right_paddle) < 50 and ball.xcor() > 320) or \
           (ball.distance(left_paddle) < 50 and ball.xcor() < -320):
            ball.bounce_x()

        # right paddle miss
        if ball.xcor() > 380:
            ball.reset()
            ball.bounce_x()
            scoreboard.left_score()
            if scoreboard.check_winner():
                game_is_on = False

        # left paddle miss
        if ball.xcor() < -380:
            ball.reset()
            ball.bounce_x()
            scoreboard.right_score()
            if scoreboard.check_winner():
                game_is_on = False

def start_screen():
    scoreboard.clear()
    scoreboard.goto(0, 0)
    scoreboard.write("Press SPACE to Start", align="center", font=("Courier", 30, "bold"))

screen.onkey(play_game, "space")
screen.onkey(play_game, "r")

start_screen()

screen.exitonclick()
