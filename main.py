import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

x=1
screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
car_manager = CarManager()
player = Player()
scoreboard = Scoreboard()
game_is_on = True
screen.listen()
screen.onkey(player.move, "Up")
def creation_loop():
    car_manager.create_car()
    screen.ontimer(creation_loop, 1000//x)
creation_loop()

while game_is_on:
    time.sleep(0.1)
    screen.update()
    scoreboard.show_level()
    car_manager.move()
    if player.ycor() > 280:
        scoreboard.increase_level()
        car_manager.increase_speed()
        x+=0.5
        player.reset()

    for car in car_manager.cars:
        if car.xcor() > 280:
            car_manager.remove_car(car)

    for car in car_manager.cars:
        if player.distance(car) <20:
            scoreboard.game_over()
            game_is_on = False

screen.exitonclick()
