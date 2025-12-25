from turtle import Turtle
import random

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]


class CarManager:
    def __init__(self):
        self.cars =[]
        self.STARTING_MOVE_DISTANCE = 5
        self.MOVE_INCREMENT = 10

    def move(self):
        for car in self.cars:
            car.goto(car.xcor()-self.STARTING_MOVE_DISTANCE,car.ycor())

    def create_car(self):
            car = Turtle()
            car.color(random.choice(COLORS))
            car.shape("square")
            car.shapesize(stretch_wid=1,stretch_len=2)
            car.penup()
            #car.setheading(90)
            car.goto(280,random.randint(-300,300))
            self.cars.append(car)

    def remove_car(self,car):
        self.cars.remove(car)


    def increase_speed(self):
        self.STARTING_MOVE_DISTANCE += self.MOVE_INCREMENT




