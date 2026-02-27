import turtle

# Setup layar
screen = turtle.Screen()
screen.bgcolor("white")

t = turtle.Turtle()
t.speed(0)
t.width(3)

# Fungsi menggambar lingkaran
def draw_circle(radius):
    t.circle(radius)

# Gambar cangkir kopi
t.penup()
t.goto(0, -100)
t.pendown()
t.color("saddlebrown", "peru")
t.begin_fill()
draw_circle(100)
t.end_fill()

# Gambar kopi di dalam cangkir
t.penup()
t.goto(0, -80)
t.pendown()
t.color("black", "saddlebrown")
t.begin_fill()
draw_circle(80)
t.end_fill()

# Gambar pegangan cangkir
t.penup()
t.goto(100, -20)
t.pendown()
t.color("saddlebrown")
t.setheading(0)
t.circle(40, 180)
t.circle(20, 180)

# Gambar asap kopi
t.penup()
t.goto(-40, 40)
t.pendown()
t.color("gray")
t.width(2)

for i in range(3):
    t.setheading(90)
    t.circle(20, 180)
    t.penup()
    t.forward(20)
    t.pendown()

t.hideturtle()
screen.mainloop()