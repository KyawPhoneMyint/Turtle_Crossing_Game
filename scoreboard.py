from turtle import Turtle

FONT = ("Courier", 24, "normal")

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.player_level=1
        self.goto(-200,250)

    def increase_level(self):
        self.player_level+=1

    def show_level(self):
        self.clear()
        self.write(f"Level: {self.player_level}", align="center", font=FONT)

    def game_over(self):
        self.clear()
        self.home()
        self.write(f"Game Over!", align="center", font=FONT)
