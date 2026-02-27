import turtle
import time

t = turtle.Turtle()
t.speed(3)
t.width(2)

# =========================
# FUNCTION BANGUN DATAR
# =========================

def persegi_panjang(panjang, lebar):
    t.color("red")
    t.begin_fill()
    for i in range(2):
        t.forward(panjang)
        t.left(90)
        t.forward(lebar)
        t.left(90)
    t.end_fill()

def segitiga(sisi):
    t.color("yellow")
    t.begin_fill()
    for i in range(3):
        t.forward(sisi)
        t.left(120)
    t.end_fill()

def trapesium(a, b, tinggi):
    t.color("green")
    t.begin_fill()
    t.forward(a)
    t.left(120)
    t.forward(tinggi)
    t.left(60)
    t.forward(b)
    t.left(60)
    t.forward(tinggi)
    t.left(120)
    t.end_fill()

def jajar_genjang(alas, tinggi):
    t.color("blue")
    t.begin_fill()
    t.forward(alas)
    t.left(60)
    t.forward(tinggi)
    t.left(120)
    t.forward(alas)
    t.left(60)
    t.forward(tinggi)
    t.left(120)
    t.end_fill()

def segilima(sisi):
    t.color("purple")
    t.begin_fill()
    for i in range(5):
        t.forward(sisi)
        t.left(72)
    t.end_fill()

# =========================
# GAMBAR BANGUN DATAR
# =========================

t.penup()
t.goto(-250, 100)
t.pendown()
persegi_panjang(120, 60)

t.penup()
t.goto(-50, 100)
t.pendown()
segitiga(100)

t.penup()
t.goto(150, 100)
t.pendown()
trapesium(120, 80, 60)

t.penup()
t.goto(-150, -100)
t.pendown()
jajar_genjang(120, 60)

t.penup()
t.goto(100, -120)
t.pendown()
segilima(80)

time.sleep(10)
turtle.done()