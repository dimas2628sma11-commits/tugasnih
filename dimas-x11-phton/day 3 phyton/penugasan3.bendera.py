import turtle

screen = turtle.Screen()
screen.bgcolor("white")

t = turtle.Turtle()
t.speed(1)

# Menggambar bagian merah
t.penup()
t.goto(-200, 50)
t.pendown()
t.color("red")
t.begin_fill()
for _ in range(2):
    t.forward(400)
    t.right(90)
    t.forward(100)
    t.right(90)
t.end_fill()

# Menggambar bagian putih
t.penup()
t.goto(-200, -50)
t.pendown()
t.color("white")
t.begin_fill()
for _ in range(2):
    t.forward(400)
    t.right(90)
    t.forward(100)
    t.right(90)
t.end_fill()

t.hideturtle()
screen.mainloop()