from turtle import Turtle

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.r_score = 0
        self.l_score = 0
        self.font = ("Courier", 36, "normal")
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        # l_score
        self.goto(-100, 200)
        self.write(f"{self.l_score}", False, align="left", font=self.font)
        # r_score
        self.goto(100, 200)
        self.write(f"{self.r_score}", False, align="right", font=self.font)

    def left_score(self):
        self.l_score += 1
        self.update_scoreboard()
        self.check_winner()

    def right_score(self):
        self.r_score += 1
        self.update_scoreboard()
        self.check_winner()

    def check_winner(self):
        if self.l_score >= 10:
            self.game_won("Left Player")
        elif self.r_score >= 10:
            self.game_won("Right Player")

    def game_won(self, winner):
        self.clear()
        self.goto(0, 0)
        self.write(f"{winner} Wins!", False, align="center", font=("Courier", 40, "bold"))
        self.goto(0, -40)
        self.write("Press 'R' to Restart", align="center", font=("Courier", 24, "normal"))

    def reset_scores(self):
        self.l_score = 0
        self.r_score = 0
        self.clear()
        self.update_scoreboard()
