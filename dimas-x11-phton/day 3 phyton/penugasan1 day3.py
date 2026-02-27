import turtle
import time

t = turtle.Turtle()
t.speed(3)

# =========================
# FUNCTION BANGUN DATAR
# =========================

def persegi_panjang(panjang, lebar):
    for i in range(2):
        t.forward(panjang)
        t.left(90)
        t.forward(lebar)
        t.left(90)

def segitiga(sisi):
    for i in range(3):
        t.forward(sisi)
        t.left(120)

def trapesium(a, b, tinggi):
    t.forward(a)
    t.left(120)
    t.forward(tinggi)
    t.left(60)
    t.forward(b)
    t.left(60)
    t.forward(tinggi)
    t.left(120)

def jajar_genjang(alas, tinggi):
    t.forward(alas)
    t.left(60)
    t.forward(tinggi)
    t.left(120)
    t.forward(alas)
    t.left(60)
    t.forward(tinggi)
    t.left(120)

def belah_ketupat(sisi):
    for i in range(2):
        t.forward(sisi)
        t.left(60)
        t.forward(sisi)
        t.left(120)

# =========================
# POLA GAMBAR (PATTERN)
# =========================

t.penup()
t.goto(-250, 100)
t.pendown()
persegi_panjang(120, 60)

t.penup()
t.goto(0, 100)
t.pendown()
segitiga(100)

t.penup()
t.goto(200, 100)
t.pendown()
trapesium(120, 80, 60)

t.penup()
t.goto(-150, -100)
t.pendown()
jajar_genjang(120, 60)

t.penup()
t.goto(100, -100)
t.pendown()
belah_ketupat(80)

time.sleep(10)
turtle.done()