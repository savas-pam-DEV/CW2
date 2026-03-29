import turtle as t
from turtle_config import *
import random

t.shape(SHAPE)
t.pensize(PEN_SIZE)
t.color(COLOR)
t.fillcolor(FILL_COLOR)
t.speed(SPEED)

print_config()

def draw_square(size):
    for _ in range(4):
        t.forward(size)
        t.left(90)

def draw_equilateral_triangle(size):
    for _ in range(3):
        t.forward(size)
        t.left(120)

def draw_pentagon(size):
    for _ in range(5):
        t.forward(size)
        t.left(72)

def draw_house(size):
    t.pencolor("black")
    for _ in range(4):
        t.forward(size)
        t.left(90)
    t.penup()
    t.left(90)
    t.forward(size)
    t.right(90)
    t.pendown()
    t.fillcolor("darkred")
    t.begin_fill()
    t.forward(size)
    t.left(135)
    roof_side = (2**0.5) * (size / 2)
    t.forward(roof_side)
    t.left(90)
    t.forward(roof_side)
    t.left(135)
    t.end_fill()
    t.penup()
    t.right(90)
    t.forward(size)
    t.left(90)
    t.pendown()

def task1():
    start_x = -250
    y = 150
    t.penup()
    t.goto(start_x, y)
    t.setheading(0)
    t.pendown()
    t.pencolor("red")
    draw_square(80)
    t.penup()
    t.goto(start_x + 120, y)
    t.setheading(0)
    t.pendown()
    t.pencolor("green")
    draw_equilateral_triangle(80)
    t.penup()
    t.goto(start_x + 260, y - 20)
    t.setheading(0)
    t.pendown()
    t.pencolor("blue")
    draw_pentagon(60)

def task2():
    t.penup()
    t.goto(-150, -50)
    t.setheading(0)
    t.pendown()
    draw_house(100)

def task3():
    t.penup()
    t.goto(200, 0)
    t.setheading(0)
    t.pendown()
    t.speed(0)
    size = 120
    palette = ["red", "green", "blue", "orange", "purple", "brown", "cyan", "magenta"]
    for _ in range(36):
        c = random.choice(palette)
        t.pencolor(c)
        draw_square(size)
        t.penup()
        t.goto(200, 0)
        t.left(10)
        t.pendown()
    t.speed(3)

screen = t.Screen()
screen.setup(900, 600)
screen.title("Задания")

task1()
task2()
task3()

screen.onkey(lambda: t.forward(5), 'w')
screen.onkey(lambda: t.right(15), 'd')
screen.onkey(lambda: t.back(5), 's')
screen.onkey(lambda: t.left(15), 'a')
screen.onclick(lambda x, y: t.goto(x, y))

screen.listen()
t.done()