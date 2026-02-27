import turtle

# Setup layar
screen = turtle.Screen()
screen.setup(700, 700)
screen.bgcolor("white")

t = turtle.Turtle()
t.speed(0)
t.width(3)

# Fungsi menggambar lingkaran berisi
def filled_circle(radius, color):
    t.color(color)
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

# Posisi awal
t.penup()
t.goto(0, -200)
t.pendown()

# Lingkaran luar (biru)
filled_circle(200, "#0033A0")

# Lingkaran tengah (putih)
t.penup()
t.goto(0, -170)
t.pendown()
filled_circle(170, "white")

# Lingkaran dalam (biru)
t.penup()
t.goto(0, -140)
t.pendown()
filled_circle(140, "#0033A0")

# Buku terbuka (simbol pendidikan)
t.penup()
t.goto(-80, -20)
t.setheading(0)
t.pendown()
t.color("white")
t.begin_fill()
for _ in range(2):
    t.forward(70)
    t.left(90)
    t.forward(50)
    t.left(90)
t.end_fill()

t.penup()
t.goto(10, -20)
t.pendown()
t.begin_fill()
for _ in range(2):
    t.forward(70)
    t.left(90)
    t.forward(50)
    t.left(90)
t.end_fill()

# Teks sekolah
t.penup()
t.goto(0, -90)
t.color("white")
t.write(
    "SMK PRESTASI PRIMA",
    align="center",
    font=("Arial", 14, "bold")
)

t.penup()
t.goto(0, -120)
t.write(
    "CIPAYUNG",
    align="center",
    font=("Arial", 12, "normal")
)

t.hideturtle()
screen.mainloop()