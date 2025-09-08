import random
import turtle
from turtle import Turtle

tim = Turtle()
tim.hideturtle()
tim.penup()
tim.goto(300,-150)
tim.seth(90)
tim.pendown()
tim.forward(300)
color_list = ['red','green','blue','purple','black']
turtle_list = []
dict_list = {}
step_list = [5,10,15,20]
x = -350
y = 100

def check_win(tim):
    if i.xcor() >= 285:
        return True

for i in range(5):
    tim = Turtle()
    tim.penup()
    tim.shape('turtle')
    tim.color(color_list[i])
    tim_dict = {tim:color_list[i]}
    dict_list[tim] = color_list[i]
    turtle_list.append(tim)

for i in turtle_list:
    i.goto(x,y)
    y -= 50

use_in = turtle.textinput("select your Turtle", "red/green/blue/purple/black")

game_on = True
while game_on:
    random.shuffle(turtle_list)
    for i in turtle_list:
        i.forward(random.choice(step_list))
        if check_win(i):
            print(dict_list[i])
            if dict_list[i] == use_in:
                tm = Turtle()
                tm.hideturtle()
                tm.color('green')
                tm.write("You Won the Race", font=("Arial", 18, "bold"),align='center')
            else:
                tm = Turtle()
                tm.hideturtle()
                tm.color('red')
                tm.write("You Lost the Race", font=("Arial", 18, "bold"),align='center')
            game_on = False
            break
screen = turtle.Screen()
screen.exitonclick()
