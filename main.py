from turtle import Turtle, Screen


timmy_the_turtle = Turtle()
my_screen = Screen()



def move_forward():
    timmy_the_turtle.forward(25)
def move_backward():
    timmy_the_turtle.backward(25)
def move_right():
    timmy_the_turtle.right(25)
def move_left():
    timmy_the_turtle.left(25)
def clear_screen():
    timmy_the_turtle.clear()





my_screen.listen()
my_screen.onkey(key = "w", fun=move_forward)
my_screen.onkey(key = "s", fun=move_backward)
my_screen.onkey(key = "a", fun=move_left)
my_screen.onkey(key = "d", fun=move_right)
my_screen.onkey(key = "c", fun=clear_screen)
my_screen.exitonclick()